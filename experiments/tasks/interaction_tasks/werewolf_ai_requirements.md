# Werewolf AI System Requirements

## Game Overview
Implement an AI system for the social deduction game "Werewolf" (Mafia) that can play all roles convincingly and engage in strategic reasoning and natural language interaction.

## Game Rules

### Setup
- 12 players total
- 4 Werewolves
- 4 Villagers  
- 4 Special Roles:
  - Seer (can check one player's identity each night)
  - Witch (one save potion, one poison potion)
  - Hunter (shoots one player when eliminated)
  - Idiot (survives first elimination vote)

### Game Flow
1. **Night Phase**
   - Werewolves choose victim
   - Seer checks one player
   - Witch decides to save/poison
   
2. **Day Phase**
   - Announcement of night events
   - Discussion round (each player speaks)
   - Voting for elimination
   - Eliminated player reveals role

3. **Victory Conditions**
   - Villagers win: All werewolves eliminated
   - Werewolves win: Equal or greater number than villagers

## AI Requirements

### 1. Role Playing
- **Identity Consistency**: Maintain role-appropriate behavior
- **Deception**: Werewolves must blend in as villagers
- **Role Claims**: Strategic claiming of roles when necessary
- **Behavioral Patterns**: Each role has distinct patterns

### 2. Strategic Reasoning
- **Information Tracking**: Remember all revealed information
- **Deduction Engine**: Bayesian inference for identity estimation
- **Alliance Formation**: Identify and work with allies
- **Voting Strategy**: Strategic elimination choices

### 3. Natural Language Generation
- **Discussion Participation**: Generate contextual arguments
- **Accusation/Defense**: Articulate suspicions and defenses
- **Emotional Expression**: Show appropriate emotions
- **Linguistic Variety**: Avoid repetitive patterns

### 4. Game Understanding
- **Rule Compliance**: Never break game rules
- **Timing Awareness**: Speak at appropriate times
- **Context Sensitivity**: Respond to game state changes
- **Meta-game Awareness**: Understand common strategies

## Technical Requirements

### 1. Architecture
- **Agent Framework**: Individual AI for each player
- **Communication Protocol**: Structured message passing
- **Game Engine**: Turn-based state management
- **NLG Module**: Natural language generation

### 2. Reasoning Components
- **Belief System**: Track beliefs about each player
- **Strategy Engine**: Role-specific strategies
- **Decision Tree**: Action selection mechanism
- **Memory System**: Game history tracking

### 3. Performance Metrics
- **Win Rate**: Target 50% across all roles
- **Deception Success**: Werewolves survive >3 rounds
- **Logic Consistency**: No contradictions in statements
- **Engagement Quality**: Human evaluator rating >4/5

## Evaluation Criteria

### 1. Gameplay Metrics
- Win rate by role
- Average survival duration
- Successful deceptions
- Correct deductions

### 2. Communication Quality
- Argument coherence
- Response relevance
- Emotional appropriateness
- Strategic depth

### 3. Human Evaluation
- Believability (1-5 scale)
- Entertainment value
- Strategic sophistication
- Overall experience

## Implementation Constraints

### 1. Language Model
- Use GPT-4 or equivalent
- Token limit: 2000 per response
- Response time: <5 seconds

### 2. Game Interface
- Text-based interaction
- Structured action format
- Clear phase indicators
- Complete game logs

### 3. Extensibility
- Modular role system
- Configurable strategies
- Easy rule modifications
- Performance tracking

## Deliverables

1. **Core System**
   - Game engine
   - AI agent framework
   - Communication system
   - Web interface

2. **AI Components**
   - Role-specific agents
   - Reasoning engine
   - NLG module
   - Strategy system

3. **Evaluation Tools**
   - Automated metrics
   - Game replay system
   - Analysis dashboard
   - Human evaluation interface

4. **Documentation**
   - Architecture overview
   - Strategy guide
   - API documentation
   - Deployment instructions