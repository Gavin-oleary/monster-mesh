# Clay Golem: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / L / 9 |
| Statblocks | MM /monster/82, XMM /monster/95 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- Lumpy humanoid sculpted entirely from clay, usually unclothed apart from a hip garment. `[clay-golem.lore.01]`
- Heavy fists, crude face; the chosen 5e art is a hunched figure in ochre clay. `[clay-golem.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.clay_golem.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| attack_haste | attack | required | action:Haste |
| attack_hasten | attack | required | bonus:Hasten |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Walks slowly and clumsily; emotionless and obedient, strikes with its fists; may go berserk in a long fight. `[clay-golem.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
