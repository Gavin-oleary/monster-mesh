# Clockwork Horror: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / S / 2 |
| Statblocks | MCV1SC /monster/1 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 120 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 60.0 cm (space 5 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Mechanical spider with four legs, a crystal eye on the front of its head and two small limbs below. `[clockwork-horror.lore.01]`
- Body cast as one piece of polished metal covered in pulsing runes. `[clockwork-horror.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.clockwork_horror.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_rotating_saw | attack | required | action:Rotating Saw |
| attack_lightning_jolt | attack | required | action:Lightning Jolt |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Works in a strict hierarchy of horror types. `[clockwork-horror.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
