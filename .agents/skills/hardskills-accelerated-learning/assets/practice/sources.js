const sourceReviews = [
  {
    "title": "Skills that transfer",
    "routes": [
      "learn",
      "algo",
      "interview",
      "language",
      "feedback",
      "wellbeing"
    ],
    "checked": "2026-12-31",
    "finding": "Pan and Rickard’s 2018 meta-analysis found that the benefit of practice testing on a different task varied with the kind of transfer assessed.",
    "idea": "Change one constraint after an unaided attempt. Score the new task separately and record any hints.",
    "trigger": "A new audience, skill, assessment format or claim about the size of the effect.",
    "links": [
      {
        "label": "Pan and Rickard · abstract and DOI",
        "url": "https://pubmed.ncbi.nlm.nih.gov/29733621/"
      },
      {
        "label": "Roediger and Karpicke · retention experiment",
        "url": "https://pubmed.ncbi.nlm.nih.gov/16507066/"
      }
    ]
  },
  {
    "title": "From a request to a merged change",
    "routes": [
      "review",
      "code",
      "write"
    ],
    "checked": "2026-12-31",
    "finding": "A GitHub CLI user asked for formatted tables in issue 3488. The maintainers merged pull request 3519 on 23 August 2021. This was a feature request.",
    "idea": "Sketch a two-column report with empty cells and unequal widths. Predict the output before comparing your design with the change.",
    "trigger": "A new CLI or template version. Check current help and one local example before relying on historical behavior.",
    "links": [
      {
        "label": "Original request",
        "url": "https://github.com/cli/cli/issues/3488"
      },
      {
        "label": "Merged implementation",
        "url": "https://github.com/cli/cli/pull/3519"
      },
      {
        "label": "Formatting manual",
        "url": "https://cli.github.com/manual/gh_help_formatting"
      }
    ]
  },
  {
    "title": "Supported runtimes",
    "routes": [
      "code",
      "workspace",
      "compatibility"
    ],
    "checked": "2026-12-31",
    "finding": "Python lists version-specific documentation and support dates. Node.js distinguishes current, long-term support and end-of-life releases.",
    "idea": "Record the local version and the version the project supports. Repeat one harmless smoke test on the target version if available.",
    "trigger": "A runtime upgrade, support deadline or user report from a different version.",
    "links": [
      {
        "label": "Python support table",
        "url": "https://www.python.org/downloads/"
      },
      {
        "label": "Python manuals by version",
        "url": "https://www.python.org/doc/versions/"
      },
      {
        "label": "Node.js releases",
        "url": "https://nodejs.org/en/about/previous-releases"
      }
    ]
  },
  {
    "title": "SQL joins and versions",
    "routes": [
      "sql",
      "store",
      "bi"
    ],
    "checked": "2026-12-31",
    "finding": "PostgreSQL describes a left join as preserving each left row at least once. Multiple matches can duplicate a value used in a sum. The current manual can target a different release than the installed server.",
    "idea": "Write down the intended row grain and hand-check the sum with duplicate tags, missing tags and two equal order amounts.",
    "trigger": "Changing the grouping key, SQL dialect, server release or join cardinality.",
    "links": [
      {
        "label": "PostgreSQL join examples",
        "url": "https://www.postgresql.org/docs/current/tutorial-join.html"
      },
      {
        "label": "PostgreSQL version policy",
        "url": "https://www.postgresql.org/support/versioning/"
      }
    ]
  },
  {
    "title": "Browser support and usability",
    "routes": [
      "web",
      "ux",
      "quality",
      "game"
    ],
    "checked": "2026-12-31",
    "finding": "Baseline summarizes feature availability across browsers. W3C says that a tool alone cannot determine whether a site meets accessibility standards.",
    "idea": "Pair a support check with a manual test for keyboard focus, text enlargement and recovery from an error.",
    "trigger": "A change in target devices, browser support, input method or component behavior.",
    "links": [
      {
        "label": "MDN Baseline",
        "url": "https://developer.mozilla.org/en-US/docs/Glossary/Baseline"
      },
      {
        "label": "W3C evaluation overview",
        "url": "https://www.w3.org/WAI/test-evaluate/"
      }
    ]
  },
  {
    "title": "Docker lab retirement",
    "routes": [
      "cloud",
      "ops"
    ],
    "checked": "2026-12-31",
    "finding": "Docker announced an end to hosted Play with Docker services on 1 March 2026. Docker Learn offers a separate container course.",
    "idea": "Check the course prerequisites. Draw the volume lifecycle first, then test whether a disposable record survives container replacement.",
    "trigger": "The learner lacks a local runtime, the course changes or the provider announces a new environment.",
    "links": [
      {
        "label": "Docker announcement",
        "url": "https://forums.docker.com/t/play-with-docker-is-deprecated-and-will-be-unavailable-starting-march-1-2026-learn-about-alternatives/151177"
      },
      {
        "label": "Docker Learn",
        "url": "https://docs.docker.com/learn/paths/get-started-with-docker-containers/"
      }
    ]
  },
  {
    "title": "Recovering after a short interruption",
    "routes": [
      "reliability",
      "design",
      "lead",
      "ledger"
    ],
    "checked": "2026-12-31",
    "finding": "GitHub reported a 43-second connectivity interruption in October 2018 and 24 hours 11 minutes of degraded service. Its report describes divergent database writes and delayed work.",
    "idea": "Separate reconnection, record reconciliation and backlog recovery on a timeline. Define a separate completion signal for each.",
    "trigger": "Different consistency requirements, failure boundaries or procedures. Treat the incident as historical evidence.",
    "links": [
      {
        "label": "GitHub incident account",
        "url": "https://github.blog/news-insights/company-news/oct21-post-incident-analysis/"
      },
      {
        "label": "Google SRE postmortems",
        "url": "https://sre.google/sre-book/postmortem-culture/"
      }
    ]
  },
  {
    "title": "API calls and retries",
    "routes": [
      "api",
      "automation"
    ],
    "checked": "2026-12-31",
    "finding": "GitHub’s REST guidance recommends webhooks where practical and discusses conditional requests when polling is needed.",
    "idea": "Replay a fictional event twice. Check that one draft is produced and the second event is recognized as a duplicate.",
    "trigger": "A change in endpoint, authentication, quotas or event delivery. Check the actual provider’s rules.",
    "links": [
      {
        "label": "GitHub REST recommendations",
        "url": "https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api"
      }
    ]
  },
  {
    "title": "Model and tool evaluations",
    "routes": [
      "ai",
      "ml",
      "agent",
      "defense"
    ],
    "checked": "2026-12-31",
    "finding": "SWE-bench evaluates software tasks drawn from repository issues. NIST’s AI risk playbook offers voluntary practices selected for the use case.",
    "idea": "Write a small evaluation for the actual workflow. Include a missing answer and a request that exceeds the granted permissions. Record errors and needed human review.",
    "trigger": "A new model, dataset, tool permission, benchmark split, deployment context or evaluation method.",
    "links": [
      {
        "label": "SWE-bench FAQ",
        "url": "https://www.swebench.com/SWE-bench/faq/"
      },
      {
        "label": "NIST AI RMF playbook",
        "url": "https://airc.nist.gov/airmf-resources/playbook/"
      }
    ]
  },
  {
    "title": "Reading financial statements",
    "routes": [
      "finance",
      "business",
      "decision",
      "ledger"
    ],
    "checked": "2026-12-31",
    "finding": "The SEC guide distinguishes income, cash flows, equity and balance sheet information.",
    "idea": "For a fictional credit sale, show the sale and the later receipt on separate dates. Explain which decision changes if the customer pays late.",
    "trigger": "A different reporting basis, jurisdiction, entity, filing period or amended statement.",
    "links": [
      {
        "label": "SEC introductory guide",
        "url": "https://www.sec.gov/about/reports-publications/investorpubsbegfinstmtguide"
      },
      {
        "label": "EDGAR filing search",
        "url": "https://www.sec.gov/edgar/search/"
      }
    ]
  },
  {
    "title": "YouTube Shorts view definitions",
    "routes": [
      "social",
      "video",
      "marketing"
    ],
    "checked": "2026-12-31",
    "finding": "From 31 March 2025, Shorts views count starts and replays. YouTube retained the earlier measure as engaged views.",
    "idea": "Compare equivalent periods using the same field. For a new opening, measure continued watching separately from reach.",
    "trigger": "A report spanning a metric change, a new export field or a change in audience or traffic source.",
    "links": [
      {
        "label": "YouTube Shorts definitions",
        "url": "https://support.google.com/youtube/answer/10059070?hl=en"
      },
      {
        "label": "Reach reports",
        "url": "https://support.google.com/youtube/answer/9314355?hl=en"
      }
    ]
  },
  {
    "title": "Diagnosing a search traffic drop",
    "routes": [
      "marketing",
      "bi"
    ],
    "checked": "2026-12-31",
    "finding": "Google’s troubleshooting guide lists ranking changes, seasonality and other possible causes of a traffic decline.",
    "idea": "Compare equivalent weeks by query, page and region. Mark updates on the timeline, then test an alternative explanation such as a seasonal decline in demand.",
    "trigger": "A change in reporting, indexing, page structure or search demand.",
    "links": [
      {
        "label": "Traffic diagnosis",
        "url": "https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops"
      },
      {
        "label": "Ranking update history",
        "url": "https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history"
      }
    ]
  },
  {
    "title": "Open collections for visual research",
    "routes": [
      "print",
      "studio",
      "governance",
      "research"
    ],
    "checked": "2026-12-31",
    "finding": "The Met identifies eligible public-domain artwork images under its Open Access program. The Library of Congress curates reuse sets.",
    "idea": "Pick a work with an item-level rights record. Describe a composition principle, then create a new layout with your own material.",
    "trigger": "A different work, asset file, intended use or rights statement. Record the exact item and credit information.",
    "links": [
      {
        "label": "Met Open Access",
        "url": "https://www.metmuseum.org/hubs/open-access"
      },
      {
        "label": "Library of Congress reuse sets",
        "url": "https://www.loc.gov/free-to-use/"
      }
    ]
  },
  {
    "title": "Video and audio training assets",
    "routes": [
      "audio",
      "video",
      "studio"
    ],
    "checked": "2026-12-31",
    "finding": "Blackmagic Design lists training videos and project files for selected Resolve lessons.",
    "idea": "Use a lesson suited to your version. Repeat the technique on footage or audio you own, export twice and review the delivery copy on another device.",
    "trigger": "A different software edition, media license, delivery format or playback environment.",
    "links": [
      {
        "label": "DaVinci Resolve training",
        "url": "https://www.blackmagicdesign.com/products/davinciresolve/training"
      },
      {
        "label": "Fairlight",
        "url": "https://www.blackmagicdesign.com/products/davinciresolve/fairlight"
      }
    ]
  },
  {
    "title": "Local data in Indonesia",
    "routes": [
      "research",
      "bi",
      "business",
      "product"
    ],
    "checked": "2026-12-31",
    "finding": "BPS Kota Pontianak lists a 2026 city yearbook and a separate regional output publication covering 2021–2025. The index establishes the titles. The underlying tables were not checked here.",
    "idea": "Find a suitable table. Record the year measured, geographic unit, denominator and any revision. Check whether city data can answer the specific business question.",
    "trigger": "A new edition, boundary change or revised series. Do not infer provincial totals from city figures.",
    "links": [
      {
        "label": "BPS Kota Pontianak · publications",
        "url": "https://pontianakkota.bps.go.id/id"
      }
    ]
  },
  {
    "title": "Market and customer discovery",
    "routes": [
      "sales",
      "product",
      "business",
      "feedback"
    ],
    "checked": "2026-12-31",
    "finding": "The SBA planning guide separates customer research from competitive analysis. HubSpot’s sales course covers targeting buyers and tailoring outreach.",
    "idea": "Write two different explanations for the same lost order. Try a neutral interview question that would distinguish the two.",
    "trigger": "A new market, product, audience or purchasing process. Use actual customer evidence for demand claims.",
    "links": [
      {
        "label": "SBA business planning",
        "url": "https://www.sba.gov/counseling/plan-your-business/"
      },
      {
        "label": "HubSpot inbound sales",
        "url": "https://academy.hubspot.com/courses/inbound-sales"
      }
    ]
  },
  {
    "title": "Process improvement",
    "routes": [
      "process",
      "lead",
      "decision"
    ],
    "checked": "2026-12-31",
    "finding": "Lean Enterprise Institute describes mapping the current process before designing a future one.",
    "idea": "Time a sample handoff from intake to delivery. Identify a waiting period, change one step and compare elapsed time and rework.",
    "trigger": "A process change, volume change or different definition of completion.",
    "links": [
      {
        "label": "Value stream mapping",
        "url": "https://www.lean.org/lexicon-terms/value-stream-mapping/"
      }
    ]
  },
  {
    "title": "Board documentation",
    "routes": [
      "hardware",
      "compatibility"
    ],
    "checked": "2026-12-31",
    "finding": "Arduino’s UNO R3 page includes a pinout and links to documentation for other board models.",
    "idea": "Identify the exact board on paper and compare the revision and labels against the relevant reference. Flag any mismatch for review.",
    "trigger": "A different revision, component substitution, datasheet update or missing operating limit.",
    "links": [
      {
        "label": "Arduino UNO R3 documentation",
        "url": "https://docs.arduino.cc/hardware/uno-rev3/"
      }
    ]
  },
  {
    "title": "Writing for navigation",
    "routes": [
      "write",
      "ux",
      "language",
      "quality"
    ],
    "checked": "2026-12-31",
    "finding": "W3C recommends structural headings so assistive technology can identify and navigate sections.",
    "idea": "Rewrite a long procedure with meaningful headings. Ask a reader to find a recovery step using only the heading list.",
    "trigger": "A different audience, translation, document format or publishing system.",
    "links": [
      {
        "label": "W3C writing guidance",
        "url": "https://www.w3.org/WAI/tips/writing/"
      },
      {
        "label": "Plain language resources",
        "url": "https://digital.gov/guides/plain-language"
      }
    ]
  },
  {
    "title": "From a roadmap to a work sample",
    "routes": [
      "learn",
      "interview",
      "workspace"
    ],
    "checked": "2026-12-31",
    "finding": "The roadmap.sh homepage separates roles, skills and best practices. Forage offers virtual work simulations. Each provider sets its own access and usage terms.",
    "idea": "Select one requirement from a target job. Use the directory to identify a prerequisite, then design a small original example with a review checklist.",
    "trigger": "A change in job scope, access, course availability or terms for publishing work samples.",
    "links": [
      {
        "label": "Developer roadmaps",
        "url": "https://roadmap.sh/"
      },
      {
        "label": "Upstream license",
        "url": "https://github.com/nilbuild/developer-roadmap/blob/master/license"
      },
      {
        "label": "Forage simulations",
        "url": "https://www.theforage.com/"
      }
    ]
  },
  {
    "title": "Rust migration by comparison",
    "routes": [
      "rustPort"
    ],
    "checked": "2027-01-02",
    "finding": "The video caption names rust-anything. The candidate repository describes incremental ports and replay checks. The caption does not identify the owner.",
    "idea": "Use one pure function and record the smallest mismatching input. Compare behavior before benchmarking the full call path.",
    "trigger": "A different repository, source-language boundary, tool revision or input range.",
    "links": [
      {
        "label": "TikTok caption · ciptadwipajayaa",
        "url": "https://www.tiktok.com/@ciptadwipajayaa/video/7725786135217196306"
      },
      {
        "label": "Rust Anything · reviewed README",
        "url": "https://github.com/erkamyaman/rust-anything/blob/48ca811a623498d378918a48a6a7f8cfd66003b5/README.md"
      },
      {
        "label": "Rust testing guide",
        "url": "https://doc.rust-lang.org/book/ch11-01-writing-tests.html"
      }
    ]
  },
  {
    "title": "When to split a task into roles",
    "routes": [
      "handoff"
    ],
    "checked": "2027-01-02",
    "finding": "The TikTok caption names Agency Agents. The repository includes specialist role descriptions and example collaborations. A role name establishes no credentials.",
    "idea": "Have one person or assistant switch roles against a fixed brief. Compare the number of verified corrections and time spent with one pass.",
    "trigger": "New access grants, added integrations or any change to who owns the final action.",
    "links": [
      {
        "label": "TikTok caption · Jeremi",
        "url": "https://www.tiktok.com/@jeremijaya/video/7723854203336117556"
      },
      {
        "label": "Agency Agents · reviewed examples",
        "url": "https://github.com/msitarzewski/agency-agents/blob/74c8bb7343a5d86dacb5498d866e97fd772104d0/examples/README.md"
      },
      {
        "label": "Anthropic · agent design",
        "url": "https://www.anthropic.com/engineering/building-effective-agents"
      }
    ]
  },
  {
    "title": "Automation inputs and approvals",
    "routes": [
      "n8n",
      "make",
      "zapier",
      "chatDraft"
    ],
    "checked": "2027-01-02",
    "finding": "The Instagram carousel points to five tutorials. n8n distinguishes test and production webhooks. Make documents tools and knowledge. Zapier documents a separate approval step for workflows.",
    "idea": "Build the same draft-only example on paper for one platform. Include duplicate delivery, missing approval and a changed draft.",
    "trigger": "A tutorial uses an older interface, plan, permission model or connector.",
    "links": [
      {
        "label": "Instagram · tutorial cards",
        "url": "https://www.instagram.com/p/DhmgJVhlh_S/"
      },
      {
        "label": "n8n · Webhook node",
        "url": "https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/"
      },
      {
        "label": "Make · AI Agents",
        "url": "https://help.make.com/meet-the-new-make-ai-agents-app"
      },
      {
        "label": "Zapier · approvals",
        "url": "https://help.zapier.com/hc/en-us/articles/41776074420493-Add-approval-steps-to-your-agent-s-instructions"
      },
      {
        "label": "Creator · WhatsApp example",
        "url": "https://www.theaiautomators.com/whatsapp-agent-replaces-social-media-team/"
      }
    ]
  },
  {
    "title": "Separate retrieval from tool access",
    "routes": [
      "concepts"
    ],
    "checked": "2027-01-02",
    "finding": "The concepts tutorial covers automation vocabulary. RAG supplies retrieved evidence to a model. MCP defines how a client and server expose capabilities. These solve different problems.",
    "idea": "Compare a static policy lookup, a retrieval step and a tool request. Remove unnecessary steps for a short, fixed policy.",
    "trigger": "A change in document access, protocol version or retrieval quality.",
    "links": [
      {
        "label": "Creator · automation concepts",
        "url": "https://www.theaiautomators.com/100-ai-automation-concepts-you-need-to-know/"
      },
      {
        "label": "n8n · retrieved context",
        "url": "https://docs.n8n.io/advanced-ai/rag-in-n8n/"
      },
      {
        "label": "MCP · architecture",
        "url": "https://modelcontextprotocol.io/docs/learn/architecture"
      }
    ]
  },
  {
    "title": "Ten ways to ask a better question",
    "routes": [
      "prompt1",
      "prompt2",
      "prompt3",
      "prompt4",
      "prompt5",
      "prompt6",
      "prompt7",
      "prompt8",
      "prompt9",
      "prompt10"
    ],
    "checked": "2027-01-02",
    "finding": "Generasi AI presents ten prompting patterns across slides 2–6. These local prompts add checks for assumptions, uncertainty and transfer. A simulated panel is a single model’s output.",
    "idea": "Compare one narrow prompt with an ordinary request on the same input. Blind-score both outputs for preserved facts, missing constraints and usefulness.",
    "trigger": "A new model, audience, evidence source or decision criterion.",
    "links": [
      {
        "label": "Instagram · Generasi AI",
        "url": "https://www.instagram.com/p/DhmHTo1I_IL/"
      },
      {
        "label": "Claude · prompt engineering overview",
        "url": "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview"
      }
    ]
  }
];
