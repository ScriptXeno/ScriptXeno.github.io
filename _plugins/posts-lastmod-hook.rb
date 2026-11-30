#!/usr/bin/env ruby
#
# Sets post.data['last_modified_at'] (feeds the visible "Updated" date, BlogPosting
# dateModified and sitemap <lastmod>) from the last commit that actually changed the post.
#
# Site-wide maintenance commits (image CDN swaps, tag cleanups, script removals) must NOT
# count as content updates: they made 47 of 71 posts claim the same 2026-09-20 "update".
# So we skip:
#   - any commit whose message contains [skip-lastmod]  (tag future bulk commits with it)
#   - the historical bulk commits listed in BULK_COMMITS (made before the tag existed)
# A `last_modified_at:` set in front matter always wins.

BULK_COMMITS = %w[
  7c8f249 b718b96 b7f15d2 0f29fa8 aae3fc6 fd6363c 94d19e0 a0a377d 604841d
].freeze

Jekyll::Hooks.register :posts, :post_init do |post|
  next if post.data['last_modified_at'] # explicit front matter wins

  log = `git log --pretty="%h %ad" --date=iso --invert-grep --grep="\\[skip-lastmod\\]" -- "#{post.path}"`
  commits = log.lines.map(&:strip).reject { |l| l.empty? || BULK_COMMITS.include?(l.split(' ', 2).first) }

  # The oldest remaining commit is the post's creation; only later commits are updates.
  post.data['last_modified_at'] = commits.first.split(' ', 2).last if commits.size > 1
end

# Tab pages (_tabs/*.md) have no `date` front matter to fall back on, so unlike
# posts, last_modified_at must always be set from git history -- otherwise
# Jekyll::Document#date defaults to the build time, and jekyll-sitemap reports
# that as <lastmod>, making every deploy look like a content change even when
# the page hasn't been touched in over a year.
Jekyll::Hooks.register :tabs, :post_init do |tab|

  lastmod_date = `git log -1 --pretty="%ad" --date=iso "#{ tab.path }"`
  tab.data['last_modified_at'] = lastmod_date unless lastmod_date.empty?

end
