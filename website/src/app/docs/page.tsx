"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import {
  BookOpen,
  Download,
  Terminal,
  Layers,
  Code,
  Settings,
  FileText,
  HelpCircle,
  ArrowRight,
} from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import { cn } from "@/lib/utils";

const docSections = [
  {
    title: "Getting Started",
    description: "Install Brave Trace and run your first traceroute in under a minute.",
    href: "/installation",
    icon: Download,
  },
  {
    title: "Project Overview",
    description: "Learn about Brave Trace architecture, design decisions, and capabilities.",
    href: "/features",
    icon: BookOpen,
  },
  {
    title: "Installation Guide",
    description: "Detailed instructions for Windows, Linux, macOS, pip, pipx, and virtual environments.",
    href: "/installation",
    icon: Layers,
  },
  {
    title: "CLI Usage",
    description: "Learn how to use the brave-trace command line interface effectively.",
    href: "/commands",
    icon: Terminal,
  },
  {
    title: "Command Reference",
    description: "Complete reference for all available commands, arguments, and options.",
    href: "/commands",
    icon: Code,
  },
  {
    title: "Examples",
    description: "Practical examples covering common use cases and scenarios.",
    href: "/examples",
    icon: FileText,
  },
  {
    title: "Configuration",
    description: "Configure Brave Trace behavior, output formats, and defaults.",
    href: "/roadmap",
    icon: Settings,
  },
  {
    title: "FAQ",
    description: "Frequently asked questions about installation, usage, and troubleshooting.",
    href: "/faq",
    icon: HelpCircle,
  },
];

export default function DocsPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-6xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Documentation"
          title="Learn Brave Trace"
          description="Everything you need to install, configure, and use Brave Trace for network route intelligence."
        />

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
          {docSections.map((section, i) => {
            const Icon = section.icon;
            return (
              <motion.div
                key={section.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.4, delay: i * 0.06 }}
              >
                <Link
                  href={section.href}
                  className={cn(
                    "group block rounded-2xl border border-border bg-card p-6",
                    "transition-all duration-300",
                    "hover:border-primary/30 hover:shadow-lg hover:shadow-primary/5 hover:-translate-y-1"
                  )}
                >
                  <div className="mb-4 inline-flex items-center justify-center w-10 h-10 rounded-xl bg-primary/10 text-primary transition-colors group-hover:bg-primary group-hover:text-white">
                    <Icon size={20} />
                  </div>
                  <h3 className="font-heading text-lg font-semibold text-foreground mb-2">
                    {section.title}
                  </h3>
                  <p className="text-sm text-secondary leading-relaxed mb-3">
                    {section.description}
                  </p>
                  <span className="inline-flex items-center gap-1 text-sm text-primary font-medium opacity-0 group-hover:opacity-100 transition-opacity">
                    Read more <ArrowRight size={14} />
                  </span>
                </Link>
              </motion.div>
            );
          })}
        </div>
      </div>
    </PageWrapper>
  );
}
