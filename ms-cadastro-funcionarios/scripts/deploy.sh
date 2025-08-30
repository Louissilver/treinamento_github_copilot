#!/bin/bash

# Deploy script for ms-cadastro-funcionario

# Configuration
APP_NAME="ms-cadastro-funcionario"
DOCKER_COMPOSE_FILE="docker/docker-compose.yml"
BACKUP_DIR="backups"
MAX_BACKUPS=5

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Logging function
log() {
    echo -e "${2:-$GREEN}[$(date +'%Y-%m-%d %H:%M:%S')] $1${NC}"
}

# Error handling
error_exit() {
    log "$1" "$RED"
    exit 1
}

# Check requirements
check_requirements() {
    log "Checking requirements..."
    
    if ! command -v docker &> /dev/null; then
        error_exit "Docker is not installed"
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        error_exit "Docker Compose is not installed"
    fi
}

# Create backup
create_backup() {
    log "Creating backup..." "$YELLOW"
    
    # Create backup directory if it doesn't exist
    mkdir -p "$BACKUP_DIR"
    
    # Create backup of MongoDB data
    BACKUP_FILE="$BACKUP_DIR/backup_$(date +%Y%m%d_%H%M%S).gz"
    docker-compose -f "$DOCKER_COMPOSE_FILE" exec -T mongodb mongodump --archive --gzip > "$BACKUP_FILE" || error_exit "Failed to create backup"
    
    # Rotate old backups
    ls -t "$BACKUP_DIR"/backup_*.gz 2>/dev/null | tail -n +$((MAX_BACKUPS + 1)) | xargs -r rm
    
    log "Backup created successfully: $BACKUP_FILE"
}

# Deploy application
deploy() {
    log "Starting deployment..." "$YELLOW"
    
    # Pull latest images
    log "Pulling latest images..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" pull || error_exit "Failed to pull images"
    
    # Build images
    log "Building images..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" build || error_exit "Failed to build images"
    
    # Create backup before deployment
    create_backup
    
    # Deploy with zero downtime
    log "Deploying new version..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" up -d || error_exit "Failed to deploy"
    
    # Wait for health checks
    log "Waiting for services to be healthy..."
    sleep 10
    
    # Check service health
    docker-compose -f "$DOCKER_COMPOSE_FILE" ps | grep -q "healthy" || error_exit "Services are not healthy"
    
    log "Deployment completed successfully!"
}

# Main execution
main() {
    check_requirements
    deploy
}

# Execute main function
main
