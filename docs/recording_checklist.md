# Video Recording Checklist - Galactus Defence

## Pre-Recording Setup (5 minutes)

- [ ] Close all unnecessary applications
- [ ] Set screen resolution to 1920x1080
- [ ] Increase VS Code font size to 16+ for visibility
- [ ] Clear terminal: `clear`
- [ ] Navigate to project root: `cd /Users/admin/Documents/galactus_defence`
- [ ] Test GUI runs: `python main_gui.py` (then close)
- [ ] Position VS Code and terminal windows
- [ ] Have file explorer open to project structure

## Recording Segments

### Segment 1: Introduction & Architecture (3-4 minutes)

**Script**: "This is the Galactus Defence simulation - a distinction-level AI project..."

**Actions**:

1. Show file structure in explorer
2. Open `core/grid.py` - explain toroidal grid
3. Open `core/hero.py` - show hero classes and energy system
4. Open `ai/pathfinding.py` - highlight A* algorithm
5. Open `ai/decision.py` - show threat assessment logic

### Segment 2: Live Demo (4-5 minutes)

**Script**: "Let me demonstrate the interactive simulation..."

**Actions**:

1. Run `python main_gui.py`
2. Show UI elements and legend
3. Place 3-4 heroes of different types
4. Click "Start Simulation"
5. Let it run for 30-45 seconds showing:
   - Heroes moving autonomously
   - Energy depleting in real-time
   - Log updates
6. Use "Move Hero" command
7. Trigger a dynamic event
8. Show public sentiment changes

### Segment 3: Testing & Quality (2 minutes)

**Script**: "Professional development includes comprehensive testing..."

**Actions**:

1. Open terminal
2. Run `python -m pytest tests/ -v`
3. Show tests passing
4. Briefly show test files
5. Show README.md documentation

### Segment 4: Ethical Considerations (2 minutes)

**Script**: "The simulation models real ethical dilemmas..."

**Actions**:

1. In running simulation, demonstrate Franklin vs civilians scenario
2. Show decision logging
3. Explain transparency and user control
4. Show how different choices affect outcomes

### Segment 5: Conclusion (1 minute)

**Script**: "This implementation demonstrates advanced programming concepts..."

**Actions**:

1. Summarize key features shown
2. Highlight modular architecture
3. Mention extensibility
4. Close with professional development practices

## Key Messages to Emphasize

- **Technical Excellence**: Modular design, comprehensive testing, documentation
- **AI Sophistication**: A* pathfinding, threat assessment, adaptive behavior
- **Ethical Considerations**: Transparent decision-making, user agency
- **Real-time Interactivity**: Live updates, energy management, responsive UI
- **Professional Quality**: Version control, testing, documentation

## Backup Talking Points

- If simulation runs too fast: "Notice how quickly the AI processes complex decisions"
- If heroes cluster: "The AI prioritizes strategic positioning and coordination"
- If energy depletes quickly: "Resource management is crucial - every action has consequences"
- If technical issues: "Let me show you the underlying code that makes this possible"

## Post-Recording Notes

- Total target time: 12-15 minutes
- Upload with title: "Galactus Defence: Advanced AI Simulation with Ethical Decision Making"
- Include timestamps in description for each major section
- Mention technologies used: Python, Tkinter, A*, OOP design patterns
