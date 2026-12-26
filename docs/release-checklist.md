# Release checklist

The core standalone integration is complete. This checklist distinguishes automated verification from remaining production checks.

## Confirmed during integration

- [x] Three HTML applications joined with relative navigation.
- [x] Original postcard assets bundled.
- [x] Desktop and mobile viewport journey tested with intercepted API responses.
- [x] Draft restoration and return navigation tested.
- [x] Gift, fragment and upload request paths tested using synthetic data.
- [x] Live Supabase read requests verified.
- [x] Climate endpoint connectivity checked.

## Before a broad public launch

- [ ] Open the published HTTPS URL and all three module routes.
- [ ] Confirm the current backend, storage bucket and data retention choices.
- [ ] Review database grants and RLS for public reads, allowed inserts and restricted updates/deletes.
- [ ] Review object storage policies, image validation, limits and removal procedures.
- [ ] Confirm no server-side secrets or private data are in committed source.
- [ ] Review public location, birth-year and media exposure; minimize sensitive data.
- [ ] Define moderation, abuse controls and how users report or remove content.
- [ ] Use a controlled test world, gift and image to verify real writes and persistence, ideally in staging.
- [ ] Check actual camera capture, mobile touch controls, keyboard navigation and supported browsers.
- [ ] Inspect failed API requests and browser console messages on the hosted origin.
- [ ] Verify image rights and third-party attributions.
- [ ] Record known limitations and update the README with verified deployment information.

Do not treat mock-backed tests as a security audit or claim measured educational outcomes without evaluation.
