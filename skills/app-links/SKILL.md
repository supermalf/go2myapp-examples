---
name: app-links
description: Make and look after links and QR codes that open the App Store on iPhones, Google Play on Android phones and a website everywhere else. Use when someone needs an app download link, one QR code for both stores, a separate link for each poster, shop or campaign, scan statistics, a check for dead store links, or a move away from Firebase Dynamic Links.
---

# App links with go2myapp

Use the go2myapp MCP server at `https://go2myapp.com/mcp`. The person signs in on a page of go2myapp and chooses what you may do. Without MCP, use the REST API described in `https://go2myapp.com/openapi.json` with a key in `Authorization: Bearer`. Ask the person to put the key in an environment variable; never ask for it in the chat.

## Make a link

1. Get the App Store address, the Google Play address and a website. One store is enough. If you only know the app's name, look the addresses up and show them before you go on: many apps have similar names.
2. Call `create_link` with `ios_url`, `android_url` and `fallback_url`. Most iPads present themselves as a Mac and get `fallback_url`, so it should be a page with an App Store button.
3. Call `test_link`. If a destination is broken, say which and why. Don't hand over a code that you haven't tested.
4. Give the short address and the SVG of the QR code. SVG is for print, PNG for screens.

## Several places

One link for each decision the person could make: a poster they might move, a shop they might drop. Name them campaign, place, piece, in lower case with hyphens: `spring-leeds-window`. Give them all one tag. List the names and ask before you make more than ten; the plan has a limit, which `get_account` shows. Make them with one call to `create_links`: what they share once, and a name for each. Either all are made or none.

## Change a link

Printed codes keep pointing at the same link, so a change reaches everybody who scans. Say what the link does now and what it will do, and wait for a yes. After `update_link`, call `test_link`. The answer holds the old values: keep them in your reply so that it can be undone.

## What needs a look

When someone asks how their links are doing or what to improve, start with `get_advice`. It lists dead destinations, links about to end, a missing store that many visitors needed, visits that fell and links nobody has used. It follows plain rules and doesn’t know what is printed or planned, so ask before you change anything.

## By country

`country_urls` sends people in some countries to another address, on every device. It replaces the whole list: read the link first and send back the countries that should stay. The country comes from the visitor's internet address, so it is wrong for some people, such as those on a VPN. Paid plans only.

## Comparing two pages

`second_urls` gives an address a second one, such as another custom product page in the App Store (`ppid=`) or another listing in Google Play (`listing=`). `second_share` is the percentage of visitors who go there. An empty object ends it. We share visitors out by chance, so our visit counts never say which page is better: compare installs or sign-ups in the owner's own statistics. Pro and Business.

## Statistics

`get_stats` counts visits and scans, not installs. Say so when someone asks about downloads. Compare places over the same days, and don't call a difference of a few scans a result.

## For print

At least 2 cm wide in the hand, a tenth of the reading distance on a wall. Dark on light. An empty border four squares wide. The short address in letters underneath.

## Moving from Firebase Dynamic Links

They stop on 11 January 2027. Links on page.link can't be saved; links on the person's own domain can. The person exports a CSV with Google Takeout and brings it in at `https://go2myapp.com/import`. go2myapp doesn't carry a link through an installation (deferred deep linking): if the app depends on that, say so and suggest a service with an SDK.
