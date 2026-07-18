"use client";

import { motion } from "framer-motion";
import { Tag } from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";

const changelog = [
  {
    version: "0.1.0",
    date: "July 18, 2026",
    title: "Initial Release",
    changes: [
      { type: "added" as const, text: "Core traceroute parsing for Windows and Unix-like systems" },
      { type: "added" as const, text: "ASN and RDAP lookup via ipwhois" },
      { type: "added" as const, text: "Reverse DNS resolution for all hops" },
      { type: "added" as const, text: "Geo-location lookup (country, city, ISP, coordinates, timezone)" },
      { type: "added" as const, text: "Intelligent route classification engine" },
      { type: "added" as const, text: "Rich terminal table output with colors" },
      { type: "added" as const, text: "Cross-platform support (Windows, Linux, macOS)" },
      { type: "added" as const, text: "PyPI packaging with pip install brave-trace" },
      { type: "added" as const, text: "Python module execution via python -m brave_trace" },
      { type: "added" as const, text: "Professional project structure with setuptools" },
    ],
  },
];

const typeColors = {
  added: "text-green-700 bg-green-50 border-green-200",
  changed: "text-blue-700 bg-blue-50 border-blue-200",
  fixed: "text-amber-700 bg-amber-50 border-amber-200",
  removed: "text-red-700 bg-red-50 border-red-200",
};

export default function ChangelogPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Changelog"
          title="What&apos;s New"
          description="Track every change, improvement, and fix across all Brave Trace releases."
        />

        <div className="space-y-10">
          {changelog.map((release, i) => (
            <motion.div
              key={release.version}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.1 }}
              className="rounded-2xl border border-border bg-card p-6 sm:p-8"
            >
              <div className="flex flex-wrap items-center gap-3 mb-2">
                <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-primary/10 text-primary font-mono text-sm font-semibold">
                  <Tag size={14} />
                  v{release.version}
                </span>
                <span className="text-sm text-secondary">{release.date}</span>
              </div>
              <h3 className="font-heading text-xl font-semibold text-foreground mb-6">
                {release.title}
              </h3>
              <ul className="space-y-3">
                {release.changes.map((change, j) => (
                  <li key={j} className="flex items-start gap-3">
                    <span className={`inline-flex px-2 py-0.5 rounded text-xs font-medium border shrink-0 mt-0.5 ${typeColors[change.type]}`}>
                      {change.type}
                    </span>
                    <span className="text-sm text-secondary">{change.text}</span>
                  </li>
                ))}
              </ul>
            </motion.div>
          ))}
        </div>
      </div>
    </PageWrapper>
  );
}
