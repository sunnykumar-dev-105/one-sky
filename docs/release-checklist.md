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

- [x] All three deployed HTTPS routes returned HTTP 200.
- [x] A controlled live world insert returned HTTP 201 and read-back returned HTTP 200.
- [x] Browser regression at desktop and mobile sizes, including simulated lost response and unchanged retry recovery.
- [ ] Recheck the latest deployment in an actual browser after the new commit is published.
- [ ] Confirm the current backend, storage bucket and data retention choices.
- [ ] Review database grants and RLS for public reads, allowed inserts and restricted updates/deletes.
- [ ] Review object storage policies, image validation, limits and removal procedures.
- [ ] Confirm no server-side secrets or private data are in committed source.
- [ ] Review public location, birth-year and media exposure; minimize sensitive data.
- [ ] Define moderation, abuse controls and how users report or remove content.
- [ ] Verify real gift and image/fragment writes, ideally in staging. Remove the controlled release-test world via the database administrator rather than opening public delete permissions.
- [ ] Check actual camera capture, mobile touch controls, keyboard navigation and supported browsers.
- [ ] Inspect failed API requests and browser console messages on the hosted origin.
- [ ] Verify image rights and third-party attributions.
- [ ] Record known limitations and update the README with verified deployment information.

Do not treat mock-backed tests as a security audit or claim measured educational outcomes without evaluation.
