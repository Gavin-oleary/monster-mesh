# Hydroloth: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 9 |
| Statblocks | MPMM /monster/132, MTF /monster/69 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 152 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 76.0 cm (space 5 ft) |
| Movement | walk 20 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Squat toad-like humanoid yugoloth with warty yellow mucus-covered skin marked with ancient symbols. `[hydroloth.lore.01]`
- Bulbous frog eyes, clawed webbed hands and feet, and gliding flaps under the arms; usually crouches. `[hydroloth.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.hydroloth.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_steal_memory | attack | required | action:Steal Memory (1/Day) |
| attack_claws | attack | required | action:Claws |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Mercenary yugoloth that serves whoever pays. `[hydroloth.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
