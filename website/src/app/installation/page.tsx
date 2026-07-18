"use client";

import { motion } from "framer-motion";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import CodeBlock from "@/components/ui/CodeBlock";

const platforms = [
  {
    name: "Windows",
    steps: [
      { label: "Install via pip", code: "pip install brave-trace" },
      { label: "Or install via pipx (isolated)", code: "pipx install brave-trace" },
      { label: "Verify installation", code: "brave-trace trace 8.8.8.8" },
    ],
  },
  {
    name: "macOS",
    steps: [
      { label: "Install via pip", code: "pip3 install brave-trace" },
      { label: "Or install via pipx", code: "pipx install brave-trace" },
      { label: "Verify installation", code: "brave-trace trace 8.8.8.8" },
    ],
  },
  {
    name: "Linux (Ubuntu / Debian)",
    steps: [
      { label: "Ensure Python 3.10+ is installed", code: "python3 --version" },
      { label: "Install via pip", code: "pip3 install brave-trace" },
      { label: "Verify installation", code: "brave-trace trace 8.8.8.8" },
    ],
  },
  {
    name: "Kali Linux",
    steps: [
      { label: "Install via pip", code: "pip3 install brave-trace" },
      { label: "Or use pipx for isolation", code: "pipx install brave-trace" },
      { label: "Verify installation", code: "brave-trace trace 8.8.8.8" },
    ],
  },
];

export default function InstallationPage() {
  return (
    <PageWrapper>
      <div className="mx-auto max-w-4xl px-6 py-20 sm:py-28">
        <SectionHeading
          badge="Installation"
          title="Install Brave Trace"
          description="Get started in seconds. Brave Trace supports Windows, Linux, and macOS."
        />

        {/* Quick Install */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5 }}
          className="rounded-2xl border border-border bg-card p-6 sm:p-8 mb-12"
        >
          <h3 className="font-heading text-xl font-semibold text-foreground mb-2">
            Quick Install
          </h3>
          <p className="text-secondary text-sm mb-4">
            The fastest way to install Brave Trace on any platform.
          </p>
          <CodeBlock code="pip install brave-trace" language="bash" />
        </motion.div>

        {/* Virtual Environment */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5, delay: 0.1 }}
          className="rounded-2xl border border-border bg-card p-6 sm:p-8 mb-12"
        >
          <h3 className="font-heading text-xl font-semibold text-foreground mb-2">
            Using a Virtual Environment
          </h3>
          <p className="text-secondary text-sm mb-4">
            Recommended for development to avoid dependency conflicts.
          </p>
          <div className="space-y-3">
            <CodeBlock
              code={`# Create a virtual environment\npython -m venv venv\n\n# Activate it\n# Windows:\nvenv\\Scripts\\activate\n# Linux/macOS:\nsource venv/bin/activate\n\n# Install Brave Trace\npip install brave-trace`}
              language="bash"
            />
          </div>
        </motion.div>

        {/* Development Install */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5, delay: 0.15 }}
          className="rounded-2xl border border-border bg-card p-6 sm:p-8 mb-16"
        >
          <h3 className="font-heading text-xl font-semibold text-foreground mb-2">
            Development Install
          </h3>
          <p className="text-secondary text-sm mb-4">
            Clone the repository and install in editable mode for development.
          </p>
          <CodeBlock
            code={`git clone https://github.com/PratikRajputBrave/brave-route-intelligence.git\ncd brave-route-intelligence\npip install -e .`}
            language="bash"
          />
        </motion.div>

        {/* Platform-specific */}
        <SectionHeading
          badge="Platforms"
          title="Platform-specific instructions"
          description="Detailed installation steps for each supported operating system."
        />

        <div className="space-y-8">
          {platforms.map((platform, i) => (
            <motion.div
              key={platform.name}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.08 }}
              className="rounded-2xl border border-border bg-card p-6 sm:p-8"
            >
              <h3 className="font-heading text-xl font-semibold text-foreground mb-6">
                {platform.name}
              </h3>
              <div className="space-y-5">
                {platform.steps.map((step, j) => (
                  <div key={j}>
                    <p className="text-sm text-secondary mb-2">
                      <span className="inline-flex items-center justify-center w-5 h-5 rounded-full bg-primary/10 text-primary text-xs font-bold mr-2">
                        {j + 1}
                      </span>
                      {step.label}
                    </p>
                    <CodeBlock code={step.code} language="bash" />
                  </div>
                ))}
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </PageWrapper>
  );
}
