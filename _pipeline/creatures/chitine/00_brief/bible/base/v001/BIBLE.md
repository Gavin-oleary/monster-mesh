# Chitine: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / S / 1/2 |
| Statblocks | MPMM /monster/39, VGM /monster/28 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 122 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 61.0 cm (space 5 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Small spider-like humanoid with four arms, each with an extra joint, and clawed hands and feet for climbing. `[chitine.lore.01]`
- Faceted eyes and mandibles on the face; spins webs from an opening in its belly. `[chitine.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.chitine.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_dagger | attack | required | action:Dagger |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Climbs walls and fights with several daggers at once; serves the choldrith and Lolth. `[chitine.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
