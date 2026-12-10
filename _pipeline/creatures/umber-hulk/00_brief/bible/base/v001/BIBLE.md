# Umber Hulk: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 5 |
| Statblocks | MM /monster/399, XMM /monster/448 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 259 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 129.5 cm (space 10 ft) |
| Movement | walk 30 ft, burrow 20 ft |

## Appearance

Canon: 5e/5.5e.

- Looks like a cross between a gorilla and a beetle; bulky body covered in chitin plates. `[umber-hulk.lore.01]`
- Huge pair of mandibles (about 8 in each) over a mouth of rows of triangular teeth; compound eyes on the sides of the head plus small ape-like eyes. `[umber-hulk.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.umber_hulk.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_claw | attack | required | action:Claw |
| attack_mandibles | attack | required | action:Mandibles |
| attack_rend | attack | required | action:Rend |
| attack_confusing_gaze | attack | required | bonus:Confusing Gaze |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Burrows through rock and ambushes from tunnels near corridors; its gaze confuses those who meet it. `[umber-hulk.lore.04]`
- Smarter than it lets on; mostly solitary, sometimes a mother with young. `[umber-hulk.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
