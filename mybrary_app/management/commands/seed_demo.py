"""Fill the database with demo data for screenshots.

Usage:
    python manage.py seed_demo                      # seed around the user "reader123"
    python manage.py seed_demo --username someone   # seed around a different user
    python manage.py seed_demo --reset              # remove the demo data, then seed again

Safe to run more than once: existing demo rows are reused, not duplicated.
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from mybrary_app.models import Book, Comment, Friend, Library, Post, SocialGroup, User

DEMO_PASSWORD = 'mybrary-demo'

# (title, author, description, location, rating, copies, loaned)
MAIN_BOOKS = [
    ('The Hobbit', 'J.R.R. Tolkien', 'Bilbo Baggins leaves the Shire on an unexpected journey with thirteen dwarves and a wizard.', 'Living room shelf', 5, 1, False),
    ('Pride and Prejudice', 'Jane Austen', 'Elizabeth Bennet and Mr. Darcy misjudge each other across a season of balls and visits.', 'Bedroom shelf', 4, 1, False),
    ('Dune', 'Frank Herbert', 'Paul Atreides is drawn into the politics and prophecy of the desert planet Arrakis.', 'Living room shelf', 5, 2, True),
    ('The Martian', 'Andy Weir', 'An astronaut stranded on Mars has to science his way to survival.', 'Office', 5, 1, True),
    ('Educated', 'Tara Westover', 'A memoir about growing up off the grid in Idaho and finding a way into education.', 'Nightstand', 4, 1, False),
    ('Project Hail Mary', 'Andy Weir', 'A lone astronaut wakes up with no memory and a mission to save Earth.', 'Office', 5, 1, False),
    ('Where the Crawdads Sing', 'Delia Owens', 'A girl raised alone in the North Carolina marshes becomes a murder suspect.', 'Bedroom shelf', 3, 1, False),
    ('Atomic Habits', 'James Clear', 'Practical advice on building good habits through small, steady changes.', 'Office', 4, 1, False),
    ('The Name of the Wind', 'Patrick Rothfuss', 'Kvothe tells the story of how he became the most notorious wizard of his age.', 'Living room shelf', 4, 1, False),
    ('Little Women', 'Louisa May Alcott', 'Four March sisters grow up in New England during and after the Civil War.', 'Bedroom shelf', 4, 1, False),
    ('Sapiens', 'Yuval Noah Harari', 'A brief history of humankind from the Stone Age to the present.', 'Nightstand', 3, 1, False),
    ('The Night Circus', 'Erin Morgenstern', 'Two young magicians compete inside a circus that opens only at night.', 'Living room shelf', 5, 1, False),
]

# Other readers, each with a library, a few books and a post.
OTHER_USERS = [
    {
        'username': 'bookworm_maya', 'first_name': 'Maya', 'last_name': 'Torres',
        'library': "Maya's Bookshelf",
        'books': [('Circe', 'Madeline Miller'), ('The Song of Achilles', 'Madeline Miller'), ('Mexican Gothic', 'Silvia Moreno-Garcia')],
        'post': ('Greek myth retellings?', 'Just finished Circe and loved it. What other myth retellings should I add to my shelf?'),
    },
    {
        'username': 'sam_reads', 'first_name': 'Sam', 'last_name': 'Okafor',
        'library': "Sam's Sci-Fi Stack",
        'books': [('Foundation', 'Isaac Asimov'), ('The Left Hand of Darkness', 'Ursula K. Le Guin'), ('Neuromancer', 'William Gibson')],
        'post': ('Classic sci-fi club', 'Starting a slow read of the classics, one a month. Foundation is first. Anyone want to join?'),
    },
    {
        'username': 'priya_pages', 'first_name': 'Priya', 'last_name': 'Shah',
        'library': 'Cozy Corner',
        'books': [('The House in the Cerulean Sea', 'TJ Klune'), ('Anxious People', 'Fredrik Backman'), ('Remarkably Bright Creatures', 'Shelby Van Pelt')],
        'post': ('Comfort reads for winter', 'Looking for warm, low-stakes books for the cold months. Here is my list so far.'),
    },
]

# Posts by the main user: (title, description, book titles from MAIN_BOOKS)
MAIN_POSTS = [
    ('Rereading Dune before the movie', 'Second time through and I am catching so much more. Who else has a favorite house?', ['Dune']),
    ('Andy Weir double feature', 'Read The Martian and Project Hail Mary back to back. Rocky is the best character of the year.', ['The Martian', 'Project Hail Mary']),
    ('Lending library is open', 'My copy of The Martian is on loan right now, but The Hobbit and The Night Circus are free to borrow.', ['The Hobbit', 'The Night Circus']),
]

# Comments: (commenter username or None for the main user, post title, text)
COMMENTS = [
    ('sam_reads', 'Rereading Dune before the movie', 'House Atreides, obviously. The second read is so much better.'),
    ('bookworm_maya', 'Andy Weir double feature', 'Rocky! Fist my bump.'),
    ('priya_pages', 'Lending library is open', 'Could I borrow The Night Circus next?'),
    (None, 'Greek myth retellings?', 'The Song of Achilles if you have not read it yet, then Ariadne.'),
    (None, 'Classic sci-fi club', 'Count me in. I have never read Foundation.'),
    ('bookworm_maya', 'Comfort reads for winter', 'Legends & Lattes would be perfect for this list.'),
]

GROUPS = [
    ('Sci-Fi & Fantasy Fans', 'Space operas, epic quests and everything in between.', ['sam_reads', 'bookworm_maya']),
    ('Classics Book Club', 'One classic a month, discussed slowly.', ['priya_pages']),
    ('Cozy Reads', 'Warm, low-stakes books and the drinks that go with them.', ['priya_pages', 'bookworm_maya']),
]


class Command(BaseCommand):
    help = 'Fill the database with demo libraries, books, posts, comments, groups and friends for screenshots.'

    def add_arguments(self, parser):
        parser.add_argument('--username', default='reader123',
                            help='Existing user to build the demo around (default: reader123).')
        parser.add_argument('--reset', action='store_true',
                            help='Delete the demo data first, then seed again.')

    @transaction.atomic
    def handle(self, *args, **options):
        try:
            main = User.objects.get(username=options['username'])
        except User.DoesNotExist:
            raise CommandError(
                f"No Mybrary user named '{options['username']}'. Sign up through the app first "
                "(accounts made with createsuperuser are not Mybrary users), or pass --username."
            )

        if options['reset']:
            self.reset(main)

        library, _ = Library.objects.get_or_create(owner=main, defaults={'name': f"{main.username}'s Library"})

        main_books = {}
        for title, author, description, location, rating, copies, loaned in MAIN_BOOKS:
            book, _ = Book.objects.update_or_create(
                owner=main, title=title,
                defaults=dict(author=author, description=description, library=library, location=location,
                              rating=rating, copies=copies, isLoaned=loaned),
            )
            main_books[title] = book

        users = {}
        for data in OTHER_USERS:
            user, created = User.objects.get_or_create(
                username=data['username'],
                defaults={'first_name': data['first_name'], 'last_name': data['last_name'],
                          'email': f"{data['username']}@example.com"},
            )
            if created:
                user.set_password(DEMO_PASSWORD)
                user.save()
            users[user.username] = user
            lib, _ = Library.objects.get_or_create(owner=user, defaults={'name': data['library']})
            for title, author in data['books']:
                Book.objects.get_or_create(owner=user, title=title,
                                           defaults=dict(author=author, description='', library=lib, rating=4))
            post_title, post_text = data['post']
            Post.objects.get_or_create(poster=user, title=post_title, defaults={'description': post_text})

        for title, description, book_titles in MAIN_POSTS:
            post, _ = Post.objects.get_or_create(poster=main, title=title, defaults={'description': description})
            post.book.set([main_books[t] for t in book_titles])

        for commenter, post_title, text in COMMENTS:
            author = main if commenter is None else users[commenter]
            post = Post.objects.get(title=post_title)
            Comment.objects.get_or_create(commenter=author, post=post, description=text)

        for name, description, member_names in GROUPS:
            group, _ = SocialGroup.objects.get_or_create(name=name, defaults={'description': description})
            group.members.add(main, *[users[n] for n in member_names])

        Friend.objects.get_or_create(from_user=main, to_user=users['bookworm_maya'])
        Friend.objects.get_or_create(from_user=users['sam_reads'], to_user=main)
        main.friends.add(users['bookworm_maya'], users['sam_reads'])

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {len(MAIN_BOOKS)} books for {main.username}, {len(OTHER_USERS)} other readers, "
            f"{Post.objects.count()} posts, {Comment.objects.count()} comments and {len(GROUPS)} groups."
        ))
        self.stdout.write(f"Other readers log in with password '{DEMO_PASSWORD}': " + ', '.join(users))

    def reset(self, main):
        User.objects.filter(username__in=[u['username'] for u in OTHER_USERS]).delete()
        Post.objects.filter(poster=main, title__in=[p[0] for p in MAIN_POSTS]).delete()
        Book.objects.filter(owner=main, title__in=[b[0] for b in MAIN_BOOKS]).delete()
        SocialGroup.objects.filter(name__in=[g[0] for g in GROUPS]).delete()
        self.stdout.write('Removed existing demo data.')
