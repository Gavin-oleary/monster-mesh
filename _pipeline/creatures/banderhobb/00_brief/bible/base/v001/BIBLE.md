# Banderhobb: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 5 |
| Statblocks | MPMM /monster/20, VGM /monster/8 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 137.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Looks like a giant upright toad on an ogre-sized frame, with scrawny limbs ending in long claws. `[banderhobb.lore.01]`
- Huge maw with a serpentine tongue and two rows of saw-like fangs; big blank bulbous eyes; flat flapping feet. `[banderhobb.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.banderhobb.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_tongue | attack | required | action:Tongue |
| attack_swallow | attack | required | action:Swallow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Moves silently through darkness, grabs victims with its tongue and swallows them whole. `[banderhobb.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
