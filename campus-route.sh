#!/usr/bin/env bash
# Reach the GPU server while an internet VPN is connected.
#
# Situation this is for: you are ON the campus network (en0 has a 10.x address),
# so 10.216.10.9 is reachable through the Wi-Fi router -- but a separate VPN is
# connected to give you working internet, and it swallows the route.
#
# This pins ONLY 10.216.0.0/16 to the Wi-Fi gateway and leaves everything else
# on the VPN. The gateway is detected each run, so it survives moving between
# campus subnets (10.52.x -> 10.15.x etc.), which a hard-coded route does not.
#
#   sudo ./campus-route.sh            -> pin the route
#   ./campus-route.sh --status        -> show what is set, no changes, no sudo
#
# KEEP THE VPN CONNECTED. It carries the default route; disconnecting it leaves
# you with neither internet nor (on some campus subnets) name resolution.
#
# NOT the same as vpn-split.sh. That one is for working from HOME, where the
# university is reachable only THROUGH FortiClient, and it routes 10.216.0.0/16
# INTO the tunnel -- the exact opposite of this. Running it on campus is what
# breaks server access.

UNI_NET="10.216.0.0/16"
SERVER="10.216.10.9"
WIFI_IF="en0"

gw() { ipconfig getoption "$WIFI_IF" router 2>/dev/null; }

status() {
  echo "$WIFI_IF address : $(ipconfig getifaddr "$WIFI_IF" 2>/dev/null || echo 'none')"
  echo "$WIFI_IF gateway : $(gw || echo 'none')"
  echo "default route  : $(route -n get default 2>/dev/null | awk '/interface:/{print $2}')"
  echo "route to server: $(route -n get "$SERVER" 2>/dev/null | awk '/interface:/{print $2}') "\
       "via $(route -n get "$SERVER" 2>/dev/null | awk '/gateway:/{print $2}')"
  printf "server reachable: "
  if nc -z -G 4 "$SERVER" 22 >/dev/null 2>&1; then echo "yes"; else echo "NO"; fi
}

if [ "${1:-}" = "--status" ]; then status; exit 0; fi

if [ "$(id -u)" -ne 0 ]; then
  echo "needs sudo: sudo $0"; exit 1
fi

GW=$(gw)
if [ -z "$GW" ]; then
  echo "no gateway on $WIFI_IF -- is Wi-Fi connected?"; exit 1
fi

MY_IP=$(ipconfig getifaddr "$WIFI_IF" 2>/dev/null)
case "$MY_IP" in
  10.*) ;;
  *) echo "warning: $WIFI_IF is $MY_IP, which does not look like the campus network."
     echo "         The server is a private 10.216.x address and is NOT reachable from"
     echo "         a home network or phone hotspot this way -- you would need FortiClient"
     echo "         (see vpn-split.sh). Continuing anyway." ;;
esac

route -q delete -net "$UNI_NET" >/dev/null 2>&1 && echo "removed old $UNI_NET route"
if route -q add -net "$UNI_NET" "$GW" >/dev/null 2>&1; then
  echo "$UNI_NET now goes via $GW on $WIFI_IF"
else
  echo "failed to add the route"; exit 1
fi

echo
status
