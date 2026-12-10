# Ochre Jelly: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | ooze / L / 2 |
| Statblocks | MM /monster/292, XMM /monster/325 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 20 ft, climb 20 ft |

## Appearance

Canon: 5e/5.5e.

- A giant dark yellow amoeba-like ooze. `[ochre-jelly.lore.01]`
- Thin spreading mass that pushes out pseudopods and squeezes through narrow gaps. `[ochre-jelly.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.ochre_jelly.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_pseudopod | attack | required | action:Pseudopod |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Creeps along floors, walls and ceilings; strikes with acidic pseudopods and splits when cut. `[ochre-jelly.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
