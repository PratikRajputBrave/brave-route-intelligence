"use client";

import { motion } from "framer-motion";
import { GitPullRequest, AlertCircle, Award, ShieldAlert, Terminal, ArrowRight, ExternalLink } from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import CodeBlock from "@/components/ui/CodeBlock";
import { GithubIcon } from "@/components/ui/icons";
import { siteConfig } from "@/lib/constants";

const githubStats = [
  { label: "License", value: "MIT", icon: Award },
  { label: "Issues", value: "Open to community", icon: AlertCircle },
  { label: "Pull Requests", value: "Contributions welcome", icon: GitPullRequest },
  { label: "Status", value: "Active", icon: ShieldAlert },
];

export default function GitHubPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="GitHub"
          title="Repository & Development"
          description="Brave Trace is developed transparently on GitHub. Check out the source code, issues, and releases."
        />

        {/* Quick Link Card */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5 }}
          className="rounded-2xl border border-border bg-card p-6 sm:p-8 mb-12 text-center"
        >
          <div className="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-primary/10 text-primary mb-4">
            <GithubIcon size={24} />
          </div>
          <h3 className="font-heading text-xl font-semibold text-foreground mb-2">
            Official Source Code
          </h3>
          <p className="text-secondary text-sm mb-6 max-w-md mx-auto">
            Browse the code, inspect files, and see recent commits. Feel free to star or fork the repository!
          </p>
          <a
            href={siteConfig.github}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 rounded-xl bg-primary px-6 py-3 text-base font-medium text-white transition-all hover:bg-primary-hover hover:shadow-lg hover:shadow-primary/20"
          >
            Open on GitHub
            <ExternalLink size={16} />
          </a>
        </motion.div>

        {/* Repository Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-5 mb-12">
          {githubStats.map((stat, i) => {
            const Icon = stat.icon;
            return (
              <motion.div
                key={stat.label}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.4, delay: i * 0.08 }}
                className="rounded-2xl border border-border bg-card p-5 text-center transition-all hover:border-primary/20"
              >
                <div className="flex justify-center text-primary mb-2">
                  <Icon size={20} />
                </div>
                <p className="text-sm text-secondary mb-1">{stat.label}</p>
                <p className="font-heading text-base font-semibold text-foreground">{stat.value}</p>
              </motion.div>
            );
          })}
        </div>

        {/* Clone Code */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5 }}
          className="rounded-2xl border border-border bg-card p-6 sm:p-8"
        >
          <div className="flex items-start gap-4 mb-4">
            <div className="inline-flex items-center justify-center w-10 h-10 rounded-xl bg-primary/10 text-primary shrink-0">
              <Terminal size={20} />
            </div>
            <div>
              <h3 className="font-heading text-lg font-semibold text-foreground">
                Clone the Repository
              </h3>
              <p className="text-sm text-secondary mt-1">
                Obtain a local copy of the source code via Git.
              </p>
            </div>
          </div>
          <CodeBlock code={`git clone ${siteConfig.github}.git\ncd brave-route-intelligence`} language="bash" />
        </motion.div>
      </div>
    </PageWrapper>
  );
}
