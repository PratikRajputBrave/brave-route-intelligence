"use client";

import { motion } from "framer-motion";
import {
  MessageSquare,
  Bug,
  GitPullRequest,
  BookOpen,
  Users,
  ArrowRight,
} from "lucide-react";
import { GithubIcon } from "@/components/ui/icons";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import { siteConfig } from "@/lib/constants";
import { cn } from "@/lib/utils";

const communityLinks = [
  {
    title: "GitHub Repository",
    description: "Browse the source code, star the project, and follow development.",
    href: siteConfig.github,
    icon: GithubIcon,
  },
  {
    title: "Report Issues",
    description: "Found a bug? Report it on GitHub Issues and help us improve.",
    href: `${siteConfig.github}/issues`,
    icon: Bug,
  },
  {
    title: "Discussions",
    description: "Ask questions, share ideas, and connect with other users.",
    href: `${siteConfig.github}/discussions`,
    icon: MessageSquare,
  },
  {
    title: "Pull Requests",
    description: "Contribute code improvements, fixes, and new features.",
    href: `${siteConfig.github}/pulls`,
    icon: GitPullRequest,
  },
  {
    title: "Contributing Guide",
    description: "Learn how to set up your development environment and contribute.",
    href: "/contributing",
    icon: BookOpen,
  },
  {
    title: "Contributors",
    description: "Meet the people who have contributed to Brave Trace.",
    href: `${siteConfig.github}/graphs/contributors`,
    icon: Users,
  },
];

export default function CommunityPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-6xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Community"
          title="Join the Community"
          description="Brave Trace is open source and community-driven. Get involved and help shape the future of network route intelligence."
        />

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
          {communityLinks.map((link, i) => {
            const Icon = link.icon;
            const isExternal = link.href.startsWith("http");
            const Tag = isExternal ? "a" : "a";
            return (
              <motion.div
                key={link.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.4, delay: i * 0.06 }}
              >
                <a
                  href={link.href}
                  target={isExternal ? "_blank" : undefined}
                  rel={isExternal ? "noopener noreferrer" : undefined}
                  className={cn(
                    "group block rounded-2xl border border-border bg-card p-6 h-full",
                    "transition-all duration-300",
                    "hover:border-primary/30 hover:shadow-lg hover:shadow-primary/5 hover:-translate-y-1"
                  )}
                >
                  <div className="mb-4 inline-flex items-center justify-center w-10 h-10 rounded-xl bg-primary/10 text-primary transition-colors group-hover:bg-primary group-hover:text-white">
                    <Icon size={20} />
                  </div>
                  <h3 className="font-heading text-lg font-semibold text-foreground mb-2">
                    {link.title}
                  </h3>
                  <p className="text-sm text-secondary leading-relaxed mb-3">
                    {link.description}
                  </p>
                  <span className="inline-flex items-center gap-1 text-sm text-primary font-medium opacity-0 group-hover:opacity-100 transition-opacity">
                    Visit <ArrowRight size={14} />
                  </span>
                </a>
              </motion.div>
            );
          })}
        </div>
      </div>
    </PageWrapper>
  );
}
