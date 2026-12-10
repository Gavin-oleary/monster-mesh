# Amnizu: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 18 |
| Statblocks | MPMM /monster/7, MTF /monster/6 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- Green, gruesome devil with a squat body, stubby limbs and black, silver-trimmed leathery wings. `[amnizu.lore.01]`
- Large elongated bald head with piggy eyes and a pug nose; the reference shows ornate robes and a staff. `[amnizu.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.amnizu.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_taskmaster_whip | attack | required | action:Taskmaster Whip |
| attack_blinding_rot | attack | required | action:Blinding Rot |
| attack_forgetfulness | attack | required | action:Forgetfulness |
| attack_instinctive_charm | attack | required | reaction:Instinctive Charm |
| attack_disruptive_touch | attack | required | action:Disruptive Touch |
| attack_poison_mind | attack | required | action:Poison Mind |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Ruthless, aloof devil officers who scheme constantly for advancement. `[amnizu.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
