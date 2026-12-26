# One Sky — architecture

## Runtime

A multi-document browser application. Each HTML document owns its UI and interaction state. `network.js` wraps fetch with bounded waits and avoids automatically retrying writes. Relative routes keep the site portable at a domain root or project subdirectory.

| Document | Responsibility |
| --- | --- |
| `index.html` | Location, birth-year entry, historical climate comparison, climate projections and postcard experience |
| `your-world/index.html` | Environmental catalog, visual composition, placement, presets, tradeoffs, scores, draft and world sealing |
| `commons/index.html` | Shared patches, related worlds, gifts, Memory Atlas, image upload and camera capture |

## Information flow

1. Witness calls Open-Meteo for geocoding and climate context. Original reference baseline ends in 2025.
2. The builder receives city/place, coordinates and birth year through URL parameters and a local browser snapshot.
3. Seal sends the world representation and associated indicators to the existing Supabase `world_patches` table.
4. The returned row identifier becomes the Commons route parameter.
5. Commons reads patches, gifts and fragments, and periodically refreshes visible pages. The recent lists are capped at 160 patches, 250 gifts and 180 fragments.
6. Gifts use `patch_gifts`; memory text and media use `world_fragments` and the `world-fragments` storage bucket.
7. A same-browser draft snapshot enables returning to the builder. Sealing again creates a new world.

## Boundaries

- No application build step and no separate server are required to serve the frontend.
- The public Supabase key identifies the frontend; authorization depends on database and storage policy.
- A URL world ID identifies a selected world and is not proof of user ownership.
- Public submissions may contain location, birth year, text and user-supplied images. Publication should be intentional; administrative moderation and retention require separate review.
- Climate scores are educational indicators and are not a verified lifecycle assessment.
- Network write timeouts can be ambiguous. Check Commons before retrying a submission.
- External fonts and the optional Weave studio link remain separate external services.

## Testing

The Python Playwright suite exercises the end-to-end browser journey at desktop and mobile viewport sizes against intercepts for external requests. Live database reads were separately verified. Live writes, camera devices, broader browser accessibility and production-origin policy checks remain release tasks.
