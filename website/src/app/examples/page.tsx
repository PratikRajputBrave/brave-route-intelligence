"use client";

import { motion } from "framer-motion";
import { Terminal } from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import CodeBlock from "@/components/ui/CodeBlock";
import { usageExamples } from "@/lib/constants";

export default function ExamplesPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Examples"
          title="Practical Examples"
          description="Learn how to use Brave Trace through real-world examples."
        />

        <div className="space-y-6">
          {usageExamples.map((example, i) => (
            <motion.div
              key={example.title}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.4, delay: i * 0.06 }}
              className="rounded-2xl border border-border bg-card p-6 sm:p-8 transition-all hover:border-primary/20"
            >
              <div className="flex items-start gap-4 mb-4">
                <div className="inline-flex items-center justify-center w-10 h-10 rounded-xl bg-primary/10 text-primary shrink-0">
                  <Terminal size={20} />
                </div>
                <div>
                  <h3 className="font-heading text-lg font-semibold text-foreground">
                    {example.title}
                  </h3>
                  <p className="text-sm text-secondary mt-1">
                    {example.description}
                  </p>
                </div>
              </div>
              <CodeBlock code={example.command} language="bash" />
            </motion.div>
          ))}
        </div>
      </div>
    </PageWrapper>
  );
}
