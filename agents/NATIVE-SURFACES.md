# Your app's own screens, and your folder

Your assistant's app may have its own screens: a list of goals, notes, spaces or maps. They are useful. Use them.

**But your record is this folder.** The app's lists are views. They are not your record, and they may not be shared with your other assistants or with GitHub. (In our tests, Muse says its Goals tab is a separate list from `my_plan/goal.md` and that nothing copies between them on its own.)

Your folder is yours. You can keep your own record of whatever you decide to do, and share that trail with your own repo and with any other assistant that helps you.

## What the assistant does
1. At your first session and at each weekly review, it asks you once: "Do you also keep goals or notes inside this app (for example a Goals tab)? May I read them and copy any new ones into this folder?" Your yes covers that review.
2. If you say yes, it reads the app's own lists. For each entry that is not already in `my_plan/goal.md` or the log, it writes it there in your own words. It writes one log line (what, where it came from, your yes). It never copies anything you have not seen.
3. It also tells you once about goals in `my_plan/goal.md` that the app does not show, so you can add them in the app yourself if you want.
4. If the app cannot read its own lists, it says so and asks you to paste them.
5. It never deletes or changes anything inside the app. You lose nothing by using the app's screens. The folder only gets a copy.
