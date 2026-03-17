#!/bin/bash
# Sync pi configuration to remote AI server via SSH (custom port support)

set -e

# Configuration - CHANGE THESE
REMOTE_USER="j2y"
REMOTE_HOST="your-ai-server.com"
REMOTE_PORT="2222"  # Custom SSH port
REMOTE_PI_DIR="/home/$REMOTE_USER/.pi/agent"
LOCAL_PI_DIR="$HOME/.pi/agent"

# Files/directories to sync
PI_FILES=(
  "agents/"
  "AGENTS.md"
  "settings.json"
  "keybindings.json"
  "models.json"
)

SSH_CMD="ssh -p $REMOTE_PORT $REMOTE_USER@$REMOTE_HOST"
SCP_CMD="scp -P $REMOTE_PORT"

echo "🔄 Syncing pi configuration to $REMOTE_USER@$REMOTE_HOST:$REMOTE_PORT"

# Create remote directory if it doesn't exist
$SSH_CMD "mkdir -p '$REMOTE_PI_DIR'"

# Sync files
for file in "${PI_FILES[@]}"; do
  echo "📁 Syncing $file..."
  $SCP_CMD -r "$LOCAL_PI_DIR/$file" "$REMOTE_USER@$REMOTE_HOST:$REMOTE_PI_DIR/"
done

echo "✅ Sync complete!"
echo ""
echo "💡 Remote pi restart may be needed:"
echo "   $SSH_CMD 'pkill -f pi-coding-agent'"
echo ""
echo "🔧 To install subagents on remote (if needed):"
echo "   $SSH_CMD 'pi install npm:pi-subagents'"
echo ""
echo "🔍 Verify sync:"
echo "   $SSH_CMD 'ls -la $REMOTE_PI_DIR/agents/'"
