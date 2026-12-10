# Marut: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / L / 25 |
| Statblocks | MPMM /monster/148, MTF /monster/75 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 150.0 cm (space 10 ft) |
| Movement | walk 40 ft, fly 30 ft, hover 30 ft |

## Appearance

Canon: 5e/5.5e.

- Massive humanoid statue of onyx and mechanical parts, clad in golden armour and carrying nothing. `[marut.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.marut.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_unerring_slam | attack | required | action:Unerring Slam |
| attack_blazing_edict | attack | required | action:Blazing Edict |
| attack_justify | attack | required | action:Justify |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Taciturn, with a voice like an avalanche; enforces contracts. `[marut.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
