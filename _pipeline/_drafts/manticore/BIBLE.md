# Manticore: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 3 |
| Statblocks | MM /monster/264, XMM /monster/290 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 305 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 30 ft, fly 50 ft |

## Appearance

Canon: 5e/5.5e.

- Lion's body, dragon-like leathery wings, a vaguely humanoid head with a bristling mane down the back. `[manticore.lore.01]`
- Long tail ending in a cluster of spikes it can launch; mouth with rows of shark-like teeth. `[manticore.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.manticore.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_tail_spike | attack | required | action:Tail Spike |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Opens with a volley of tail spikes, then lands to claw and bite; stays aloft when outnumbered. `[manticore.lore.04]`
- Talks, taunts and bargains with prey; craves human flesh. `[manticore.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
