#!/bin/bash

# TRG Agent Installation Script for Kiro
# This script copies the TRG agent file to Kiro

set -e

# Configuration
AGENT_NAME="trg-agent"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARED_AGENT_PATH="$SCRIPT_DIR/trg-agent.json"
KIRO_AGENT_DIR="$HOME/.kiro/agents"
KIRO_CLI_CMD="kiro-cli"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Helper functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Remove existing agent file
remove_existing_agent() {
    local target_file="$1"

    if [ -f "$target_file" ]; then
        log_info "Removing existing agent file: $target_file"
        rm "$target_file"
    fi
}

# Check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check if Kiro is installed
check_kiro() {
    if command_exists kiro-cli; then
        log_info "Kiro CLI found: $(which kiro-cli)"
        return 0
    fi
    return 1
}

# Check if virtual environment exists
check_venv() {
    if [ -d "$HOME/testrpt" ]; then
        log_info "Virtual environment $HOME/testrpt exists"
    else
        log_warning "Virtual environment $HOME/testrpt not found, creating..."
        cd "$HOME"
        uv venv testrpt
        cd -
        log_success "Virtual environment created"
    fi
}

# Clean up old files
clean_old_files() {
    [ -f "$HOME/Test_Report_for_MR217_SP5.md" ] && rm "$HOME/Test_Report_for_MR217_SP5.md" && log_info "Removed Test_Report_for_MR217_SP5.md" || true
    [ -f "$HOME/Test_Report_Template.md" ] && rm "$HOME/Test_Report_Template.md" && log_info "Removed Test_Report_Template.md" || true
    [ -d "$HOME/media" ] && rm -rf "$HOME/media" && log_info "Removed media directory" || true
    [ -f "$HOME/Test Report for MR217 SP5.docx" ] && rm "$HOME/Test Report for MR217 SP5.docx" && log_info "Removed Test Report for MR217 SP5.docx" || true
    [ -f "$HOME/Test_Report_Template.docx" ] && rm "$HOME/Test_Report_Template.docx" && log_info "Removed Test_Report_Template.docx" || true
    [ -d "$KIRO_AGENT_DIR/${AGENT_NAME}_context" ] && rm -rf "$KIRO_AGENT_DIR/${AGENT_NAME}_context" && log_info "Removed $KIRO_AGENT_DIR/${AGENT_NAME}_context directory" || true
}

# Convert docx files to markdown
convert_docx_to_md() {
    if [ ! -f "Test Report for MR217 SP5.docx" ]; then
        log_error "Required file not found: Test Report for MR217 SP5.docx"
        exit 1
    fi

    if [ ! -f "Test_Report_Template.docx" ]; then
        log_error "Required file not found: Test_Report_Template.docx"
        exit 1
    fi

    log_info "Converting Test Report for MR217 SP5.docx to markdown..."
    pandoc "Test Report for MR217 SP5.docx" -o Test_Report_for_MR217_SP5.md -t markdown
    log_success "Converted Test Report for MR217 SP5.docx"

    log_info "Converting Test_Report_Template.docx to markdown..."
    pandoc "Test_Report_Template.docx" -o Test_Report_Template.md -t markdown
    log_success "Converted Test_Report_Template.docx"
}



# Copy file for Kiro agent
install_kiro_agent() {
    local target_dir="$KIRO_AGENT_DIR"
    local target_file="$target_dir/${AGENT_NAME}.json"
    local context_dir="$target_dir/${AGENT_NAME}_context"

    # Create directory if it doesn't exist
    if [ ! -d "$target_dir" ]; then
        log_info "Creating Kiro agents directory: $target_dir"
        mkdir -p "$target_dir"
    fi

    # Create context directory
    if [ ! -d "$context_dir" ]; then
        log_info "Creating context directory: $context_dir"
        mkdir -p "$context_dir"
    fi

    # Copy context files from home directory
    log_info "Copying context files to $context_dir"
    cp "$HOME/Test_Report_for_MR217_SP5.md" "$context_dir/"
    cp "$HOME/Test_Report_Template.md" "$context_dir/"
    cp "$HOME/Test_Report_Template.docx" "$context_dir/"
    cp "$SCRIPT_DIR/format_tables.py" "$context_dir/"
    cp "$SCRIPT_DIR/update_headers.py" "$context_dir/"
    log_success "Context files copied successfully"

    # Copy agent file
    log_info "Copying Kiro agent file"
    cp "$SHARED_AGENT_PATH" "$target_file"
    log_success "Kiro agent installed successfully"

    # Show context usage percentage in prompt
    $KIRO_CLI_CMD settings chat.enableContextUsageIndicator true
    log_success "Configure kiro-cli: Show context usage percentage in prompt"
    # Enable thinking tool for complex reasoning
    $KIRO_CLI_CMD settings chat.enableThinking true
    log_success "Configure kiro-cli: Enable thinking tool for complex reasoning"

}

# Main installation logic
main() {
    echo "=========================================="
    echo "TRG Agent Installation for Kiro"
    echo "=========================================="

    # Change to home directory for all operations
    cd "$HOME"
    log_info "Working directory: $HOME"

    # Clean up existing agents first
    log_info "Cleaning up existing installations..."
    remove_existing_agent "$KIRO_AGENT_DIR/${AGENT_NAME}.json"
    clean_old_files

    # Copy docx files from script directory to home
    if [ -f "$SCRIPT_DIR/Test Report for MR217 SP5.docx" ]; then
        cp "$SCRIPT_DIR/Test Report for MR217 SP5.docx" "$HOME/"
    fi
    if [ -f "$SCRIPT_DIR/Test_Report_Template.docx" ]; then
        cp "$SCRIPT_DIR/Test_Report_Template.docx" "$HOME/"
    fi

    # Convert docx files to markdown
    convert_docx_to_md

    # Check if shared agent file exists
    if [ ! -f "$SHARED_AGENT_PATH" ]; then
        log_error "TRG agent file not found: $SHARED_AGENT_PATH"
        exit 1
    fi

    log_info "Found TRG agent file: $SHARED_AGENT_PATH"

    # Check if Python utility files exist
    if [ ! -f "$SCRIPT_DIR/format_tables.py" ]; then
        log_error "Required file not found: $SCRIPT_DIR/format_tables.py"
        exit 1
    fi
    if [ ! -f "$SCRIPT_DIR/update_headers.py" ]; then
        log_error "Required file not found: $SCRIPT_DIR/update_headers.py"
        exit 1
    fi

    # Check if Kiro is installed
    if ! check_kiro; then
        log_error "Kiro CLI is not installed."
        echo ""
        echo "Please install Kiro CLI first."
        echo ""
        exit 1
    fi

    # Check virtual environment
    check_venv

    # Install agent for Kiro
    install_kiro_agent

    echo ""
    echo "========================================="
    log_success "TRG Agent installation completed!"
    echo ""
    echo "Usage:"
    echo "  Kiro CLI: kiro-cli chat --agent $AGENT_NAME"
    echo "        or: kiro-cli chat, then /agent swap $AGENT_NAME"
    echo "========================================="
}

# Run main function
main "$@"
