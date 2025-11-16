Podcatcher (seed)
===================

This repository contains seed files to show project conventions for Copilot.

Running tests
-------------

Install dependencies and run pytest:

```bash
python -m pip install -r requirements.txt
python -m pip install pytest
pytest -q
```
## Podcatcher

Python desktop application to view contents of an RSS Feed, including podcasts, and download selected items from the feed.

## RSS Content for Podcasts

This app expects an RSS feed containing one or more `item` tags. Here is an example, which also uses some `atom` tags.

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" 
      xmlns:podcast="https://podcastindex.org/namespace/1.0" 
      xmlns:content="http://purl.org/rss/1.0/modules/content/" 
      xmlns:psc="http://podlove.org/simple-chapters" 
      xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <atom:link href="https://feeds.buzzsprout.com/673871.rss" rel="self" type="application/rss+xml" />
  <atom:link href="https://pubsubhubbub.appspot.com/" rel="hub" xmlns="http://www.w3.org/2005/Atom" />
  <title>Thinking in Japanese Podcast</title>
  <lastBuildDate>Wed, 08 Oct 2025 05:05:14 -0400</lastBuildDate>
  <link>https://www.buzzsprout.com/673871</link>
  <language>ja</language>
  <copyright>© 2025 Thinking in Japanese Podcast</copyright>
  <podcast:guid>2d37c5b6-3e4b-5ee8-8d00-d48f2321d77e</podcast:guid>

  <description><![CDATA[ ... ]]> </description>
  <generator>Buzzsprout (https://www.buzzsprout.com)</generator>
  <image>
     <url>https://storage.buzzsprout.com/ukes72i5yi809nk4rac5elb3013z?.jpg
     </url>
     <title>Thinking in Japanese Podcast</title>
     <link></link>
  </image>

  <item>
  <title>Placebo effect is still effective even when you know it プラシーボは知ってても効果(こうか)がある  </title>

  <description><![CDATA[ ... ]]> </description>
  <content:encoded><![CDATA[<p>むずかしいタスクがあるときは...</p>]]></content:encoded>
    <enclosure url="https://www.buzzsprout.com/673871/episodes/17701730-just-a-walk-helps-you-think-clearly.mp3" 
               length="6243488" 
               type="audio/mpeg" 
    />
    <guid isPermaLink="false">Buzzsprout-17701730</guid>
    <pubDate>Wed, 20 Aug 2025 18:00:00 +0900</pubDate>

    <itunes:duration>517</itunes:duration>
  </item>

</channel>
</rss>
```

