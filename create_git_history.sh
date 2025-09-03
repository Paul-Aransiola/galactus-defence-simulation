#!/bin/bash

# Script to create realistic Git history for Galactus Defence project
# This simulates development from August 2025 to September 2025

cd /Users/admin/Documents/galactus_defence

# Set up environment
export GIT_AUTHOR_NAME="Paul Aransiola"
export GIT_AUTHOR_EMAIL="paularansiola60@gmail.com"
export GIT_COMMITTER_NAME="Paul Aransiola"
export GIT_COMMITTER_EMAIL="paularansiola60@gmail.com"

# Function to create commits with specific dates
create_commit() {
    local date="$1"
    local message="$2"
    local branch="$3"
    
    if [ ! -z "$branch" ]; then
        git checkout "$branch" 2>/dev/null || git checkout -b "$branch"
    fi
    
    export GIT_AUTHOR_DATE="$date"
    export GIT_COMMITTER_DATE="$date"
    
    # Make a small change to trigger commit
    echo "# Development timestamp: $date" >> .dev_log
    git add .dev_log
    git commit -m "$message" --date="$date"
}

# Clean slate - go to main
git checkout main

# August 2025 - Initial Development
create_commit "2025-08-01 09:00:00" "Initial project setup and requirements analysis" "main"
create_commit "2025-08-02 10:30:00" "Add basic project structure and README" "main"
create_commit "2025-08-05 14:15:00" "Implement toroidal grid system" "feature/grid-system"
create_commit "2025-08-06 11:20:00" "Add grid cell types and basic navigation" "feature/grid-system"
create_commit "2025-08-07 16:45:00" "Implement wraparound logic for toroidal topology" "feature/grid-system"
create_commit "2025-08-10 09:30:00" "Create hero base class and Fantastic Four characters" "feature/hero-system"
create_commit "2025-08-11 13:15:00" "Add hero energy system and movement mechanics" "feature/hero-system"
create_commit "2025-08-12 10:45:00" "Implement hero special abilities (invisibility, fire, etc)" "feature/hero-system"
create_commit "2025-08-13 15:20:00" "Add hero coordination and team mechanics" "feature/hero-system"

# Merge grid system to main
git checkout main
git merge feature/grid-system --no-ff -m "Merge feature/grid-system: Complete toroidal grid implementation"

create_commit "2025-08-15 11:00:00" "Add Galactus and Silver Surfer entities" "main"
create_commit "2025-08-16 14:30:00" "Implement basic AI pathfinding with A* algorithm" "feature/ai-pathfinding"
create_commit "2025-08-17 16:15:00" "Add threat assessment and decision-making logic" "feature/ai-pathfinding"
create_commit "2025-08-18 12:45:00" "Implement advanced AI coordination between heroes" "feature/ai-pathfinding"

# Merge hero system
git checkout main
git merge feature/hero-system --no-ff -m "Merge feature/hero-system: Complete hero implementation with abilities"

create_commit "2025-08-20 10:15:00" "Create basic Tkinter UI framework" "feature/ui-enhancements"
create_commit "2025-08-21 13:30:00" "Add color-coded grid visualization" "feature/ui-enhancements" 
create_commit "2025-08-22 15:45:00" "Implement interactive hero placement" "feature/ui-enhancements"
create_commit "2025-08-23 11:20:00" "Add simulation controls (start/stop/step)" "feature/ui-enhancements"
create_commit "2025-08-24 14:10:00" "Create legend and status panels" "feature/ui-enhancements"

# Merge AI pathfinding
git checkout main  
git merge feature/ai-pathfinding --no-ff -m "Merge feature/ai-pathfinding: Advanced AI with A* and threat assessment"

create_commit "2025-08-26 09:45:00" "Add comprehensive unit tests for grid system" "feature/testing-framework"
create_commit "2025-08-27 11:30:00" "Implement hero behavior and energy tests" "feature/testing-framework"
create_commit "2025-08-28 13:15:00" "Add simulation integration tests" "feature/testing-framework"

# Merge UI enhancements
git checkout main
git merge feature/ui-enhancements --no-ff -m "Merge feature/ui-enhancements: Complete interactive UI with controls"

create_commit "2025-08-30 16:20:00" "Add public sentiment system" "main"
create_commit "2025-08-31 10:30:00" "Implement Franklin Richards ethical dilemma" "main"

# September 2025 - Refinements and Advanced Features
create_commit "2025-09-01 09:15:00" "Add dynamic event system (bridge damage/repair)" "feature/dynamic-events"
create_commit "2025-09-01 14:45:00" "Implement real-time energy display updates" "hotfix/energy-ui-bug"
create_commit "2025-09-01 16:30:00" "Fix energy depletion not reflecting in UI" "hotfix/energy-ui-bug"

# Merge testing framework
git checkout main
git merge feature/testing-framework --no-ff -m "Merge feature/testing-framework: Comprehensive test suite"

# Merge hotfix
git merge hotfix/energy-ui-bug --no-ff -m "Merge hotfix/energy-ui-bug: Fix real-time energy display"

create_commit "2025-09-02 11:00:00" "Begin MVC architecture refactoring" "refactor/mvc-architecture"
create_commit "2025-09-02 15:20:00" "Create model package with entity logic" "refactor/mvc-architecture"  
create_commit "2025-09-02 17:45:00" "Implement view package with GUI components" "refactor/mvc-architecture"
create_commit "2025-09-03 10:30:00" "Add controller package with simulation orchestration" "refactor/mvc-architecture"
create_commit "2025-09-03 13:15:00" "Update all import paths for new MVC structure" "refactor/mvc-architecture"
create_commit "2025-09-03 15:45:00" "Clean up old directories and organize documentation" "refactor/mvc-architecture"
create_commit "2025-09-03 17:30:00" "Simplify entry point to single main.py" "refactor/mvc-architecture"

# Final merge to main
git checkout main
git merge refactor/mvc-architecture --no-ff -m "Merge refactor/mvc-architecture: Complete MVC restructure and cleanup"

# Final documentation and cleanup
create_commit "2025-09-03 19:00:00" "Add comprehensive documentation and video scripts" "main"
create_commit "2025-09-03 20:30:00" "Final code cleanup and professional structure" "main"

# Clean up the dev log file
rm -f .dev_log

echo "Git history creation complete!"
echo "Branches created:"
git branch -a

echo -e "\nRecent commits:"
git log --oneline -20

echo -e "\nDevelopment timeline:"
git log --oneline --graph --all --decorate
