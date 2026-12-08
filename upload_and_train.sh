#!/bin/bash
# Self-contained script: upload data_vuln_v2 and start training.
# Run this while connected to VPN (or campus WiFi).
#
# Usage:
#   cd ~/Desktop/Decompiler
#   bash upload_and_train.sh
#
# It tries multiple connection methods and reports what happened.

set -e
SERVER="btechproject@10.216.10.9"
REMOTE_DIR="~/Decompiler/data_vuln_v2"
LOCAL_DIR="data_vuln_v2"

echo "=== upload_and_train.sh ==="
echo "Time: $(date)"
echo ""

# Check local data exists
if [ ! -f "$LOCAL_DIR/train.jsonl" ] || [ ! -f "$LOCAL_DIR/val.jsonl" ]; then
    echo "ERROR: $LOCAL_DIR/train.jsonl or val.jsonl not found."
    echo "Run this from ~/Desktop/Decompiler/"
    exit 1
fi
echo "Local data found: $(wc -l < "$LOCAL_DIR/train.jsonl") train, $(wc -l < "$LOCAL_DIR/val.jsonl") val records"
echo ""

# Try to find a working connection method
echo "=== Testing server connectivity ==="
CONNECTED=false
SSH_OPTS="-o ConnectTimeout=10 -o StrictHostKeyChecking=no"

# Method 1: direct (works on campus WiFi with 10.216.x.x address)
EN0=$(ipconfig getifaddr en0 2>/dev/null || echo "none")
echo "en0 IP: $EN0"

if [[ "$EN0" == 10.216.* ]]; then
    echo "Trying direct (campus WiFi, bind to en0)..."
    if ssh $SSH_OPTS -b "$EN0" "$SERVER" "echo ok" 2>/dev/null; then
        SSH_CMD="ssh -b $EN0"
        SCP_CMD="scp -o BindAddress=$EN0"
        CONNECTED=true
        echo "  -> Direct connection works!"
    fi
fi

# Method 2: through VPN tunnel (if VPN routes to 10.216.x.x)
if [ "$CONNECTED" = false ]; then
    echo "Trying through VPN tunnel (no bind)..."
    if ssh $SSH_OPTS "$SERVER" "echo ok" 2>/dev/null; then
        SSH_CMD="ssh"
        SCP_CMD="scp"
        CONNECTED=true
        echo "  -> VPN tunnel works!"
    fi
fi

# Method 3: bind to VPN interface
if [ "$CONNECTED" = false ]; then
    for iface in utun0 utun1 utun2 utun3 utun4 utun5 utun6; do
        VPN_IP=$(ifconfig "$iface" 2>/dev/null | grep "inet " | awk '{print $2}')
        if [ -n "$VPN_IP" ]; then
            echo "Trying bind to $iface ($VPN_IP)..."
            if ssh $SSH_OPTS -b "$VPN_IP" "$SERVER" "echo ok" 2>/dev/null; then
                SSH_CMD="ssh -b $VPN_IP"
                SCP_CMD="scp -o BindAddress=$VPN_IP"
                CONNECTED=true
                echo "  -> Connection via $iface works!"
                break
            fi
        fi
    done
fi

if [ "$CONNECTED" = false ]; then
    echo ""
    echo "FAILED: Cannot reach $SERVER from any interface."
    echo ""
    echo "Network state:"
    echo "  en0: $EN0"
    for iface in utun0 utun1 utun2 utun3 utun4 utun5 utun6; do
        VPN_IP=$(ifconfig "$iface" 2>/dev/null | grep "inet " | awk '{print $2}')
        [ -n "$VPN_IP" ] && echo "  $iface: $VPN_IP"
    done
    echo "  Routes to 10.x:"
    netstat -rn 2>/dev/null | grep "^10\." || echo "    (none)"
    echo ""
    echo "This VPN profile likely doesn't route to the 10.216.10.x lab subnet."
    echo "You need campus WiFi (where en0 gets a 10.216.x.x address)."
    exit 1
fi

echo ""
echo "=== Uploading data ==="
$SSH_CMD $SSH_OPTS "$SERVER" "mkdir -p $REMOTE_DIR"
$SCP_CMD $SSH_OPTS "$LOCAL_DIR/train.jsonl" "$LOCAL_DIR/val.jsonl" "$SERVER:$REMOTE_DIR/"
echo "Upload complete."

echo ""
echo "=== Verifying upload ==="
$SSH_CMD $SSH_OPTS "$SERVER" "wc -l $REMOTE_DIR/train.jsonl $REMOTE_DIR/val.jsonl"

echo ""
echo "=== Starting training ==="
$SSH_CMD $SSH_OPTS "$SERVER" 'cd ~/Decompiler && source .venv-gpu/bin/activate && \
    nohup python server/train.py \
        --data data_vuln_v2 \
        --out runs/vuln_v2 \
        --lora-r 32 \
        --lora-alpha 64 \
        --lr 1e-4 \
        --epochs 3 \
        --max-seq 2048 \
        --liger \
    > train_vuln_v2.log 2>&1 </dev/null &'

echo "Training launched in background (nohup)."
echo ""
echo "=== Verifying training started ==="
sleep 3
$SSH_CMD $SSH_OPTS "$SERVER" "ps aux | grep 'train.py.*vuln_v2' | grep -v grep" || echo "(process not found — check train_vuln_v2.log)"
echo ""
echo "To check progress later:"
echo "  $SSH_CMD $SSH_OPTS $SERVER 'tail -20 ~/Decompiler/train_vuln_v2.log'"
echo ""
echo "Done! Disconnect VPN and come back to Claude when ready."
