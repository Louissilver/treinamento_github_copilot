#!/bin/bash

# Rollback script for ms-cadastro-funcionario

# Configuration
APP_NAME="ms-cadastro-funcionario"
DOCKER_COMPOSE_FILE="docker/docker-compose.yml"
BACKUP_DIR="backups"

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

# List available backups
list_backups() {
    log "Available backups:" "$YELLOW"
    ls -lt "$BACKUP_DIR"/backup_*.gz 2>/dev/null || error_exit "No backups found"
}

# Restore backup
restore_backup() {
    if [ -z "$1" ]; then
        error_exit "Backup file not specified"
    fi
    
    BACKUP_FILE="$1"
    
    if [ ! -f "$BACKUP_FILE" ]; then
        error_exit "Backup file not found: $BACKUP_FILE"
    }
    
    log "Starting rollback process..." "$YELLOW"
    
    # Stop current services
    log "Stopping services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" down || error_exit "Failed to stop services"
    
    # Start MongoDB service
    log "Starting MongoDB service..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" up -d mongodb || error_exit "Failed to start MongoDB"
    
    # Wait for MongoDB to be ready
    sleep 10
    
    # Restore backup
    log "Restoring backup..."
    cat "$BACKUP_FILE" | docker-compose -f "$DOCKER_COMPOSE_FILE" exec -T mongodb mongorestore --archive --gzip || error_exit "Failed to restore backup"
    
    # Start all services
    log "Starting all services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" up -d || error_exit "Failed to start services"
    
    # Wait for health checks
    log "Waiting for services to be healthy..."
    sleep 10
    
    # Check service health
    docker-compose -f "$DOCKER_COMPOSE_FILE" ps | grep -q "healthy" || error_exit "Services are not healthy"
    
    log "Rollback completed successfully!"
}

# Main execution
main() {
    if [ "$1" = "list" ]; then
        list_backups
    elif [ "$1" = "restore" ]; then
        if [ -z "$2" ]; then
            log "Usage: $0 restore <backup_file>" "$RED"
            list_backups
            exit 1
        fi
        restore_backup "$2"
    else
        log "Usage: $0 {list|restore <backup_file>}" "$RED"
        exit 1
    fi
}

# Execute main function with arguments
main "$@"
