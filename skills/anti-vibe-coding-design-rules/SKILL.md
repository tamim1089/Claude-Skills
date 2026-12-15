---
name: anti-vibe-coding-design-rules
description: Concrete rules and a review test for interfaces that avoid 'vibe-coded' design: coherent information hierarchy, purposeful use of color/motion/containers, WCAG AA accessibility, spacing systems, and state coverage. Use when building or reviewing any UI to catch templated, decorative, or inaccessible design.
---

# Anti-vibe-coded interface rules

“Vibe-coded” is not a formal design category. Here it means an interface assembled from fashionable visual patterns without a coherent information hierarchy, interaction model, spacing system, or accessibility baseline.

## Repository standard

1. Start with the user’s task and content hierarchy, not a component style.
2. Give each screen one dominant focal point.
3. Do not wrap content in a card unless the boundary communicates grouping or action.
4. Do not use an icon when the adjacent text already communicates the same thing.
5. Do not use color, motion, shape, or shadow without an informational purpose.
6. Use one restrained accent color; neutral elements stay neutral.
7. Use a small spacing scale rather than unrelated one-off gaps.
8. Keep navigation location and behavior consistent across views.
9. Prefer familiar controls and visible labels over invented interactions.
10. Preserve text reflow and function at 200% zoom.
11. Keep body text within a readable measure and use real text rather than images of text.
12. Maintain at least WCAG AA contrast: 4.5:1 for ordinary text and 3:1 for large text.
13. Provide visible, high-contrast keyboard focus that is not hidden by sticky UI.
14. Make pointer targets at least 24×24 CSS pixels with spacing; target 44×44 for important and touch controls.
15. Never combine tiny text with low contrast.
16. Do not truncate primary navigation when wrapping or a wider rail is possible.
17. Use progressive disclosure only when it reduces real complexity.
18. Avoid duplicated controls and duplicated identity blocks.
19. Prefer dividers and whitespace to nested rounded containers.
20. Limit elevation levels; most reading surfaces need none.
21. Use motion to explain origin, destination, or state—not to make the UI feel “alive.”
22. Respect `prefers-reduced-motion`.
23. Use responsive breakpoints when content stops fitting, not because a device label says so.
24. Preserve hierarchy at every viewport instead of shrinking everything proportionally.
25. Test empty, loading, error, focused, hovered, active, disabled, expanded, and collapsed states.
26. Test light and dark themes independently.
27. Photograph-backed text needs a verified contrast layer and deliberate focal crop.
28. Metadata must remain readable but must not compete with the primary task.
29. A dashboard should reveal useful work, not introduce the product repeatedly.
30. Delete any element whose removal does not reduce understanding or capability.
31. When horizontal navigation overflows, expose explicit previous/next controls; never make discovery depend on hover.
32. Hide overflow controls at the actual scroll edges so affordances describe available movement rather than decorate the bar.

## Authoritative references

- [Nielsen Norman Group: Ten Usability Heuristics](https://media.nngroup.com/media/articles/attachments/Heuristic_Summary1_A4_compressed.pdf) — system status, real-world language, user control, consistency, recognition, error handling, efficiency, and aesthetic minimalism.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — normative requirements for contrast, reflow, keyboard operation, focus, predictable navigation, labels, and pointer interaction.
- [W3C: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum) — minimum target geometry and spacing rationale.
- [W3C: Distinguishable Content](https://www.w3.org/WAI/WCAG22/Understanding/distinguishable) — text contrast, non-text contrast, resize, reflow, and hover/focus content.
- [W3C: Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing) — layouts must survive user-adjusted character, word, line, and paragraph spacing.
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines) — hierarchy, harmony, consistency, adaptable layouts, familiar components, and accessibility.
- [Apple UI Design Dos and Don’ts](https://developer.apple.com/design/tips/) — practical screen-fit, legibility, organization, and interaction guidance.
- [GOV.UK Design System: Spacing](https://design-system.service.gov.uk/styles/spacing/) — a compact 5px-based responsive spacing scale instead of arbitrary margins and padding.

## Review test

For every element ask: What job does it perform? Why is it this prominent? Why is it inside a container? Why does it move? Why does it use the accent? What happens at 200% zoom, by keyboard, on touch, and without motion? If those questions do not have concrete answers, simplify or remove it.
