# Meenlock: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fey / S / 2 |
| Statblocks | MPMM /monster/153, VGM /monster/81 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 91 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 45.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Hunched, deformed fey whose long claws drag on the ground; shaggy spine-like hair over a sore-covered hide. `[meenlock.lore.01]`
- Pale hairless head with flat nose, small toothy mouth and yellow insect-like eyes. `[meenlock.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.meenlock.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_claw | attack | required | action:Claw |
| attack_shadow_teleport | attack | required | bonus:Shadow Teleport |
| attack_claws | attack | required | action:Claws |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Avoids open fights; stalks and torments victims one at a time, speaking telepathically. `[meenlock.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
