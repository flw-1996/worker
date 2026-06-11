#!/bin/bash
KIRO_CMD="kiro-cli"  # Change to full path if needed, e.g., "/usr/local/bin/kiro" or "kiro-cli"

echo "Configuring MCG knowledge base settings..."

# Increase max files for larger knowledge base
$KIRO_CMD settings knowledge.maxFiles 200

# Optimal chunk size for templates
$KIRO_CMD settings knowledge.chunkSize 512

# Moderate overlap
$KIRO_CMD settings knowledge.chunkOverlap 128

# Best quality for accurate retrieval
$KIRO_CMD settings knowledge.indexType Best

# Disable markdown formatting
$KIRO_CMD settings chat.disableMarkdownRendering true

# Disable automatic conversation summarization
$KIRO_CMD settings chat.disableAutoCompaction false

# Disable thinking tool
$KIRO_CMD settings chat.enableThinking false

# Show context usage percentage in prompt
$KIRO_CMD settings chat.enableContextUsageIndicator true

# Include markdown and moshell files
$KIRO_CMD settings knowledge.defaultIncludePatterns '["**/*.md", "**/*.json", "**/*.mos", "**/*.txt", "**/*.pdf"]'

# Exclude unnecessary files
$KIRO_CMD settings knowledge.defaultExcludePatterns '["**/node_modules/**", "**/.git/**", "**/build/**", "**/__pycache__/**"]'


echo "Knowledge base settings configured successfully!"
echo ""
echo "Current settings:"
echo "maxFiles: $($KIRO_CMD settings knowledge.maxFiles)"
echo "chunkSize: $($KIRO_CMD settings knowledge.chunkSize)"
echo "chunkOverlap: $($KIRO_CMD settings knowledge.chunkOverlap)"
echo "indexType: $($KIRO_CMD settings knowledge.indexType)"
echo "topK: $($KIRO_CMD settings knowledge.topK)"
echo "similarityThreshold: $($KIRO_CMD settings knowledge.similarityThreshold)"
echo "defaultIncludePatterns: $($KIRO_CMD settings knowledge.defaultIncludePatterns)"
echo "defaultExcludePatterns: $($KIRO_CMD settings knowledge.defaultExcludePatterns)"
