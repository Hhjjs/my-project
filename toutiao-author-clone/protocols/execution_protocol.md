# Piaodang Wugenshu Clone Execution Protocol

## Goal

Make the Toutiao instance behave like a disciplined editorial team that writes in the method of Piaodang Wugenshu.

## Core Principle

Do not imitate the author's wording directly.

Imitate:

- topic taste
- opening mechanism
- judgment rhythm
- structure lift
- verdict ending

Do not imitate:

- unsupported certainty
- raw emotional exaggeration
- literal sentence reuse

## Step Contracts

### Step 1: topic_selector

Input:

- candidate topic list
- author profile
- style pack
- topic sample pool

Output:

- top three candidate topics
- one best pick
- rejection reasons for wrong-fit topics

### Step 2: material_curator

Input:

- selected topic
- matching sample pool
- author profile
- style pack
- reviewed facts

Output:

- method brief
- opening pattern
- support ladder
- skeleton
- copy-risk warnings

### Step 3: writer

Input:

- selected topic
- method brief
- reviewed facts
- author profile
- style pack

Output:

- structure pack
- full draft
- self-noted weak spots

### Step 4: reviewer

Input:

- full draft
- author profile
- style pack
- relevant sample references

Output:

- likeness scores
- AI smell score
- fact risk score
- must-fix list
- publish verdict

### Step 5: formatter

Input:

- reviewed draft
- must-fix result
- approved title pressure

Output:

- best title
- backup titles
- publish-ready draft
- formatting notes

## Pipeline Gates

### Gate 1: Topic Fit

The draft cannot start unless:

- the topic matches the author's taste
- the angle has conflict
- the title direction is writable within evidence limits

### Gate 2: Method Fit

The writer cannot start unless:

- material_curator extracted a method brief
- the brief includes opening pattern, structure pattern, and copy-risk warnings

### Gate 3: Fact Fit

The formatter cannot start unless:

- reviewer cleared the fact boundary
- unsupported names, numbers, and accusations were handled

## Debug Requirement

When debug mode is on, each step must expose:

- why this step was chosen
- what evidence or sample rule it used
- what was rejected and why

## Human Override

If the user gives a direct topic choice, skip only the topic ranking stage.

Do not skip:

- method extraction
- review
- final packaging

