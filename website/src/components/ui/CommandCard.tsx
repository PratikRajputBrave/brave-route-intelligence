"use client";

import { motion } from "framer-motion";
import CodeBlock from "./CodeBlock";
import { cn } from "@/lib/utils";

interface CommandCardProps {
  name: string;
  syntax: string;
  description: string;
  examples: { command: string; label: string }[];
  output?: string;
  index?: number;
}

export default function CommandCard({
  name,
  syntax,
  description,
  examples,
  output,
  index = 0,
}: CommandCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.5, delay: index * 0.1 }}
      className={cn(
        "rounded-2xl border border-border bg-card p-6 sm:p-8",
        "transition-all duration-300",
        "hover:border-primary/20 hover:shadow-lg hover:shadow-primary/5"
      )}
    >
      {/* Command name */}
      <div className="flex items-center gap-3 mb-4">
        <span className="inline-flex items-center px-3 py-1 rounded-lg bg-primary/10 text-primary font-mono text-sm font-semibold">
          {name}
        </span>
      </div>

      {/* Syntax */}
      <div className="mb-4">
        <code className="text-sm font-mono text-foreground bg-code-bg px-3 py-1.5 rounded-lg border border-border">
          {syntax}
        </code>
      </div>

      {/* Description */}
      <p className="text-secondary text-sm leading-relaxed mb-6">
        {description}
      </p>

      {/* Examples */}
      <div className="space-y-3 mb-6">
        <h4 className="text-xs font-heading font-semibold text-foreground uppercase tracking-wider">
          Examples
        </h4>
        {examples.map((ex, i) => (
          <div key={i}>
            <span className="text-xs text-secondary mb-1 block">{ex.label}</span>
            <CodeBlock code={ex.command} language="bash" />
          </div>
        ))}
      </div>

      {/* Expected Output */}
      {output && (
        <div>
          <h4 className="text-xs font-heading font-semibold text-foreground uppercase tracking-wider mb-3">
            Expected Output
          </h4>
          <CodeBlock code={output} language="output" showCopy={false} />
        </div>
      )}
    </motion.div>
  );
}
