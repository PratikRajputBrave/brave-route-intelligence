"use client";

import { motion } from "framer-motion";
import { GitBranch, Code, TestTube, MessageSquare } from "lucide-react";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import CodeBlock from "@/components/ui/CodeBlock";
import { cn } from "@/lib/utils";

const steps = [
  {
    icon: GitBranch,
    title: "Fork & Clone",
    description: "Fork the repository on GitHub and clone it to your local machine.",
    code: "git clone https://github.com/YOUR_USERNAME/brave-route-intelligence.git\ncd brave-route-intelligence",
  },
  {
    icon: Code,
    title: "Set Up Development Environment",
    description: "Create a virtual environment and install the package in editable mode.",
    code: "python -m venv venv\n# Windows: venv\\Scripts\\activate\n# Linux/macOS: source venv/bin/activate\npip install -e .",
  },
  {
    icon: TestTube,
    title: "Run Tests",
    description: "Ensure all existing tests pass before making changes.",
    code: "python -m unittest discover tests",
  },
  {
    icon: MessageSquare,
    title: "Submit a Pull Request",
    description: "Push your changes and open a Pull Request on GitHub with a clear description.",
    code: "git checkout -b feature/your-feature\ngit add .\ngit commit -m \"Add your feature\"\ngit push origin feature/your-feature",
  },
];

const guidelines = [
  "Follow the existing code style and patterns",
  "Add unit tests for any new functionality",
  "Ensure all tests pass before submitting",
  "Keep Pull Requests focused and small",
  "Write clear commit messages",
  "Update documentation if needed",
  "Be respectful and constructive in discussions",
];

export default function ContributingPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Contributing"
          title="Contribute to Brave Trace"
          description="We welcome contributions of all kinds. Here's how to get started."
        />

        {/* Steps */}
        <div className="space-y-8 mb-16">
          {steps.map((step, i) => {
            const Icon = step.icon;
            return (
              <motion.div
                key={step.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: i * 0.1 }}
                className="rounded-2xl border border-border bg-card p-6 sm:p-8"
              >
                <div className="flex items-start gap-4 mb-4">
                  <div className="inline-flex items-center justify-center w-10 h-10 rounded-xl bg-primary/10 text-primary shrink-0">
                    <Icon size={20} />
                  </div>
                  <div>
                    <div className="flex items-center gap-2 mb-1">
                      <span className="text-xs font-mono text-primary font-semibold">
                        Step {i + 1}
                      </span>
                    </div>
                    <h3 className="font-heading text-lg font-semibold text-foreground">
                      {step.title}
                    </h3>
                    <p className="text-sm text-secondary mt-1">{step.description}</p>
                  </div>
                </div>
                <CodeBlock code={step.code} language="bash" />
              </motion.div>
            );
          })}
        </div>

        {/* Guidelines */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5 }}
          className="rounded-2xl border border-border bg-card p-6 sm:p-8"
        >
          <h3 className="font-heading text-xl font-semibold text-foreground mb-6">
            Guidelines
          </h3>
          <ul className="space-y-3">
            {guidelines.map((guideline, i) => (
              <li key={i} className="flex items-start gap-3 text-sm text-secondary">
                <span className="mt-1.5 w-1.5 h-1.5 rounded-full bg-primary shrink-0" />
                {guideline}
              </li>
            ))}
          </ul>
        </motion.div>
      </div>
    </PageWrapper>
  );
}
