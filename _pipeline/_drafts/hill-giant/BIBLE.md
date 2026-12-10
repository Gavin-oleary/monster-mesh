# Hill Giant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / H / 5 |
| Statblocks | MM /monster/221, XMM /monster/243 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 488 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 244.0 cm (space 15 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Ruddy brown to tanned skin, brown to black hair, eyes with red rims; crude hides and furs. `[hill-giant.lore.01]`
- Basically humanoid but pot-bellied and slouching; carries a club or tree trunk. `[hill-giant.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.hill_giant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_greatclub | attack | required | action:Greatclub |
| attack_rock | attack | required | action:Rock |
| attack_tree_club | attack | required | action:Tree Club |
| attack_trash_lob | attack | required | action:Trash Lob |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Throws boulders from high ground, then wades in with a club; clumsy but strong. `[hill-giant.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
