# frozen_string_literal: true
#
# Builds /llms.txt (link index) and /llms-full.txt (full Markdown of every indexable post)
# on every build, so they never go stale the way the hand-maintained llms.txt did.
# Posts are grouped by their `hub:` front matter; `noindex: true` posts are left out.

module ScriptXeno
  class LlmsTxtGenerator < Jekyll::Generator
    safe true
    priority :lowest

    HUBS = [
      ['claude-code', 'Claude Code & AI coding agents'],
      ['email-outreach', 'Open-source email outreach'],
      ['self-hosted-automation', 'Self-hosted automation (n8n)'],
      ['github-projects', 'GitHub projects worth your time']
    ].freeze

    def generate(site)
      base  = site.config['url'].to_s.downcase
      posts = site.posts.docs.reject { |p| p.data['noindex'] }.sort_by(&:date).reverse
      line  = ->(p) { "- [#{p.data['title']}](#{base}#{p.url}): #{p.data['description']}".rstrip }

      head = ["# #{site.config['title']}", '', "> #{site.config['description'].strip}", '',
              'ScriptXeno is written by Nakshatra Ranjan Saha (online as oceanofanything). Posts compare tools ' \
              'on current pricing, limits and setup, and walk through open-source projects found on GitHub. It is ' \
              "independent analysis, not official documentation; check each post's date and update notes for " \
              'time-sensitive details such as pricing and usage limits. MailGrab is the author\'s own project.', '']

      idx = head + ['## Topic hubs', '']
      HUBS.each { |key, name| idx << "- [#{name}](#{base}/#{key}/): Curated index of every guide on this topic." }
      HUBS.each do |key, name|
        items = posts.select { |p| p.data['hub'] == key }
        idx += ['', "## #{name}", ''] + items.map(&line) unless items.empty?
      end
      other = posts.reject { |p| p.data['hub'] }
      idx += ['', '## Other posts', ''] + other.map(&line) unless other.empty?
      idx += ['', '## Optional', '',
              "- [Full text of every post](#{base}/llms-full.txt): All indexable posts as Markdown in one file.",
              "- [About](#{base}/about/): Who writes ScriptXeno.",
              "- [RSS feed](#{base}/feed.xml)", '']

      full = head.dup
      posts.each do |p|
        full += ['---', '', "# #{p.data['title']}", '',
                 "URL: #{base}#{p.url}", "Published: #{p.date.strftime('%Y-%m-%d')}", '',
                 p.content.to_s.gsub(/\{%.*?%\}/m, '').strip, '']
      end

      site.pages << text_page(site, 'llms.txt', idx.join("\n"))
      site.pages << text_page(site, 'llms-full.txt', full.join("\n"))
    end

    private

    def text_page(site, name, body)
      page = Jekyll::PageWithoutAFile.new(site, site.source, '', name)
      page.content = body
      page.data['layout'] = nil
      page.data['sitemap'] = false
      page.data['render_with_liquid'] = false # post Markdown may contain {{ }} examples
      page
    end
  end
end
