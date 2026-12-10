# Iron Golem: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / L / 16 |
| Statblocks | MM /monster/238, XMM /monster/261 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 366 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 183.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Bipedal construct of iron shaped like an armoured guardian, smoother than a stone golem. `[iron-golem.lore.01]`
- Often carries a sword built into its body. `[iron-golem.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.iron_golem.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| attack_sword | attack | required | action:Sword |
| attack_poison_breath | attack | required | action:Poison Breath |
| attack_bladed_arm | attack | required | action:Bladed Arm |
| attack_fiery_bolt | attack | required | action:Fiery Bolt |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Obeys its maker absolutely; stands dormant when idle; fights with brute strength and breathes poison gas. `[iron-golem.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
