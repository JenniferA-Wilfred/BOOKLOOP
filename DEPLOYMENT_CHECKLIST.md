# Final practical checklist

- [ ] Local server starts without errors
- [ ] `python manage.py check` passes
- [ ] `python manage.py makemigrations` and `migrate` complete
- [ ] Signup and login work
- [ ] JPG/PNG/WEBP avatar uploads; invalid extension and >2 MB rejected
- [ ] Book form rejects blank title/author and invalid ISBN
- [ ] Edition is 1–50 and copies are 1–20
- [ ] Available/Reserved/Borrowed statuses render correctly
- [ ] Owner can edit/delete; another user cannot
- [ ] Borrow/swap inquiry can be submitted; duplicate request is blocked
- [ ] Catalog pagination works with 5 books per page
- [ ] GitHub repository has incremental commits
- [ ] Hosted site has DEBUG=False and correct ALLOWED_HOSTS
- [ ] Static and media files load on the hosted site
- [ ] Database and uploaded media persist after reload/restart
- [ ] Live URL is tested and ready to show examiner
