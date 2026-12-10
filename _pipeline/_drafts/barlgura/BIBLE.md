# Barlgura: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 5 |
| Statblocks | MM /monster/46, XMM /monster/55 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 91.5 cm (space 10 ft) |
| Movement | walk 40 ft, climb 40 ft |

## Appearance

Canon: 5e/5.5e.

- Ape-like demon resembling an orangutan: broad shoulders, long arms, short legs, matted reddish-brown fur over bluish-grey skin. `[barlgura.lore.01]`
- Two tusks jut from the jaw; six clawed digits on each hand and foot; red eyes. `[barlgura.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.barlgura.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_fist | attack | required | action:Fist |
| attack_tormenting_bite | attack | required | action:Tormenting Bite |
| attack_thrash | attack | required | action:Thrash |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Can stand upright but usually shambles on all fours; leaps and pummels with fists; can turn invisible. `[barlgura.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
