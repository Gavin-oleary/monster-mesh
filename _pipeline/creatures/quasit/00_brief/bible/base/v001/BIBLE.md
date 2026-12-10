# Quasit: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / T / 1 |
| Statblocks | MM /monster/326, XMM /monster/363 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 61 cm (provisional_lore) |
| Collision capsule | r 17.0 cm, half-height 30.5 cm (space 2.5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Tiny humanoid demon with warty green skin, spiky horns, a barbed tail and long clawed fingers and toes. `[quasit.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.quasit.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_claw | attack | required | action:Claw (Bite in Beast Form) |
| attack_scare | attack | required | action:Scare (1/Day) |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Often serves as a familiar. `[quasit.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
