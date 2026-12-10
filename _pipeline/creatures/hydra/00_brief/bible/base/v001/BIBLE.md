# Hydra: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / H / 8 |
| Statblocks | MM /monster/230, XMM /monster/253, PSK /monster/13 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 610 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Huge reptilian body on four legs with many long necks, each ending in a snapping head. `[hydra.lore.01]`
- Scaly hide in greens and browns; a heavy tail balances the cluster of necks. `[hydra.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.hydra.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_bite | attack | required | action:Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Animal-level intelligence; each severed head grows back as two. `[hydra.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
