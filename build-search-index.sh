#! /bin/sh
# Builds the Pagefind search index from the prerendered HTML.
#
# Next normally writes the HTML to .next/server/app. On Vercel, Next 16.5
# runs with Vercel's build adapter, which can put it somewhere else. Find the
# directory that holds the homepage's HTML instead of hard-coding the path.

MARKER="homepage/common.html"

SITE=""
for CANDIDATE in .next/server/app .vercel/output/static .vercel/output/functions .next; do
    if [ -f "$CANDIDATE/$MARKER" ]; then
        SITE=$CANDIDATE
        break
    fi
done

if [ -z "$SITE" ]; then
    FOUND=$(find . -path ./node_modules -prune -o -path ./public -prune -o -path "*/$MARKER" -print 2>/dev/null | head -1)
    if [ -n "$FOUND" ]; then
        SITE=${FOUND%/$MARKER}
    fi
fi

if [ -z "$SITE" ]; then
    echo "ERROR: could not find $MARKER. HTML files found:"
    find . -path ./node_modules -prune -o -name "*.html" -print 2>/dev/null | head -40
    exit 1
fi

echo "Building search index from $SITE"
exec pagefind --site "$SITE" --output-path public/_pagefind
