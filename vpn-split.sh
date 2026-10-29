#!/usr/bin/env bash
# Turn FortiClient's full tunnel into a split tunnel.
#
# Run this AFTER FortiClient says "Connected". It removes the routes that push
# all traffic through the university, and leaves one route so only the GPU
# server (10.216.x.x) goes over the VPN. Browser, WhatsApp, Claude etc. go back
# to your home Wi-Fi.
#
#   sudo ./vpn-split.sh            -> split tunnel
#   sudo ./vpn-split.sh --status   -> show routes and DNS, no changes
#   sudo ./vpn-split.sh --restore  -> hand DNS back to the router (after disconnecting)
#
# Re-run it if FortiClient reconnects, it re-pushes its routes each time.

UNI_NET="10.216.0.0/16"      # the university network the GPU server lives on
SERVER="10.216.10.9"
WIFI_IF="en0"
WIFI_SVC="Wi-Fi"
PUBLIC_DNS="1.1.1.1 8.8.8.8"  # FortiClient points DNS at university-internal servers
UNI_DNS_NET="172.16.2.248/31" # ...these two, only used as a fallback

show() {
  echo "default route : $(route -n get default 2>/dev/null | awk '/interface:/{print $2}')"
  echo "route to $SERVER : $(route -n get "$SERVER" 2>/dev/null | awk '/interface:/{print $2}')"
  echo
  netstat -rn -f inet | awk 'NR<=4 || /^(default|0\/1|128\.0\/1|10\.216|172\.16)/'
  echo
  echo "Wi-Fi DNS   : $(networksetup -getdnsservers "$WIFI_SVC" 2>&1 | tr '\n' ' ')"
  echo "resolver #1 : $(scutil --dns | awk '/^resolver #1/{f=1;next} f&&/nameserver/{printf "%s ", $3} f&&/^$/{exit}')"
  printf "name lookup : "
  if host -W 3 claude.ai >/dev/null 2>&1; then echo "working"; else echo "FAILING"; fi
}

if [ "${1:-}" = "--status" ]; then show; exit 0; fi

if [ "${1:-}" = "--restore" ]; then
  [ "$(id -u)" -eq 0 ] || { echo "needs sudo: sudo $0 --restore"; exit 1; }
  networksetup -setdnsservers "$WIFI_SVC" Empty
  echo "DNS handed back to the router"
  exit 0
fi

if [ "$(id -u)" -ne 0 ]; then
  echo "needs sudo: sudo $0"; exit 1
fi

# 1. which interface is the tunnel? FortiClient uses ppp0, some builds a utun.
TUN=$(netstat -rn -f inet | awk '$1=="0/1"||$1=="128.0/1"{print $NF; exit}')
if [ -z "$TUN" ]; then
  TUN=$(route -n get "$SERVER" 2>/dev/null | awk '/interface:/{print $2}')
fi
if [ -z "$TUN" ] || [ "$TUN" = "$WIFI_IF" ]; then
  echo "no VPN tunnel found. Connect FortiClient first, then run this again."; exit 1
fi
echo "tunnel interface: $TUN"

# 2. drop the two routes that swallow the whole internet
for r in 0.0.0.0/1 128.0.0.0/1; do
  route -q delete -net "$r" >/dev/null 2>&1 && echo "removed $r" || true
done

# 3. if the real default also got taken over, point it back at the home router
if [ "$(route -n get default 2>/dev/null | awk '/interface:/{print $2}')" != "$WIFI_IF" ]; then
  GW=$(ipconfig getoption "$WIFI_IF" router)
  route -q delete default >/dev/null 2>&1 || true
  route -q add default "$GW" >/dev/null 2>&1 && echo "default route restored via $GW ($WIFI_IF)"
fi

# 4. the one route we actually want over the VPN
route -q delete -net "$UNI_NET" >/dev/null 2>&1 || true
route -q add -net "$UNI_NET" -interface "$TUN" >/dev/null 2>&1 \
  && echo "$UNI_NET now goes over $TUN"

# 5. DNS. FortiClient repoints the resolver at university-internal servers that
#    are unreachable once the tunnel no longer carries general traffic, so every
#    hostname stops resolving. Pin the Wi-Fi service to public resolvers instead;
#    the GPU server is reached by IP, so nothing is lost.
networksetup -setdnsservers "$WIFI_SVC" $PUBLIC_DNS
dscacheutil -flushcache 2>/dev/null || true
killall -HUP mDNSResponder 2>/dev/null || true
echo "Wi-Fi DNS set to $PUBLIC_DNS"

sleep 1
if ! host -W 3 claude.ai >/dev/null 2>&1; then
  # macOS kept the VPN's resolver as the system default. Make those servers
  # reachable over the tunnel instead, so lookups work either way.
  echo "still not resolving, routing university DNS over the tunnel as well"
  route -q delete -net "$UNI_DNS_NET" >/dev/null 2>&1 || true
  route -q add -net "$UNI_DNS_NET" -interface "$TUN" >/dev/null 2>&1 || true
  dscacheutil -flushcache 2>/dev/null || true
  killall -HUP mDNSResponder 2>/dev/null || true
fi

echo
show
