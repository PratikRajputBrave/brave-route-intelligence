"use client";

import { motion } from "framer-motion";
import { CheckCircle, Clock, Sparkles } from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import { roadmapItems } from "@/lib/constants";
import { cn } from "@/lib/utils";

const statusConfig = {
  released: {
    icon: CheckCircle,
    label: "Released",
    color: "text-green-600 bg-green-50 border-green-200",
    dot: "bg-green-500",
  },
  planned: {
    icon: Clock,
    label: "Planned",
    color: "text-primary bg-primary/5 border-primary/20",
    dot: "bg-primary",
  },
  future: {
    icon: Sparkles,
    label: "Future",
    color: "text-secondary bg-card border-border",
    dot: "bg-secondary",
  },
};

export default function RoadmapPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Roadmap"
          title="Project Roadmap"
          description="Where Brave Trace is heading. Track upcoming features and improvements."
        />

        <div className="relative">
          {/* Timeline line */}
          <div className="absolute left-4 top-0 bottom-0 w-px bg-border hidden sm:block" />

          <div className="space-y-8">
            {roadmapItems.map((item, i) => {
              const config = statusConfig[item.status];
              const Icon = config.icon;
              return (
                <motion.div
                  key={item.version}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ duration: 0.4, delay: i * 0.1 }}
                  className="relative sm:pl-12"
                >
                  {/* Timeline dot */}
                  <div className={cn("absolute left-2.5 top-6 w-3 h-3 rounded-full border-2 border-background hidden sm:block", config.dot)} />

                  <div className="rounded-2xl border border-border bg-card p-6 sm:p-8">
                    <div className="flex flex-wrap items-center gap-3 mb-4">
                      <span className="font-heading text-xl font-bold text-foreground">
                        v{item.version}
                      </span>
                      <span className={cn("inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium border", config.color)}>
                        <Icon size={12} />
                        {config.label}
                      </span>
                    </div>
                    <h3 className="font-heading text-lg font-semibold text-foreground mb-4">
                      {item.title}
                    </h3>
                    <ul className="space-y-2">
                      {item.items.map((task) => (
                        <li key={task} className="flex items-start gap-2 text-sm text-secondary">
                          <span className={cn("mt-1.5 w-1.5 h-1.5 rounded-full shrink-0", item.status === "released" ? "bg-green-500" : "bg-border")} />
                          {task}
                        </li>
                      ))}
                    </ul>
                  </div>
                </motion.div>
              );
            })}
          </div>
        </div>
      </div>
    </PageWrapper>
  );
}
