# Mimic: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 2 |
| Statblocks | MM /monster/272, XMM /monster/299 |
| Body plan family | rigid_object |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 152 cm (provisional_default) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- True form is a blob-like roaming stomach covered with eyes and teeth; natural skin is rough speckled grey like granite. `[mimic.lore.01]`
- Copies objects of about its own size, matching wood, stone or metal texture and colour; in dungeons most often a chest or door. `[mimic.lore.02]`
- Wood-grain look comes from a brown pigment fluid pumped through surface capillaries, visible in wounds. `[mimic.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.mimic.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_pseudopod | attack | required | action:Pseudopod |
| attack_bite | attack | required | action:Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Waits motionless until prey touches it, then sprouts pseudopods, glues the victim with adhesive and bites. `[mimic.lore.05]`
- After a meal it usually moves on, changes form and waits again. `[mimic.lore.06]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-05
