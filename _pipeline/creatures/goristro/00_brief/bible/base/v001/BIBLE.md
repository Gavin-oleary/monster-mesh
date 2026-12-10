# Goristro: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / H / 17 |
| Statblocks | MM /monster/200, XMM /monster/220 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 549 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 274.5 cm (space 15 ft) |
| Movement | walk 50 ft |

## Appearance

Canon: 5e/5.5e.

- Giant minotaur-like demon with curling horns, red-brown hide and brass bands on its arms. `[goristro.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.goristro.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_fist | attack | required | action:Fist |
| attack_hoof | attack | required | action:Hoof |
| attack_gore | attack | required | action:Gore |
| attack_brutal_gore | attack | required | action:Brutal Gore |
| attack_slam | attack | required | action:Slam |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Living siege engine used by demon lords. `[goristro.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
