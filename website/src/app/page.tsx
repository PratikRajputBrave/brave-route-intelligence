"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import {
  ArrowRight,
  Terminal,
  Shield,
  Zap,
  Heart,
  Download,
} from "lucide-react";
import { GithubIcon } from "@/components/ui/icons";
import PageWrapper from "@/components/layout/PageWrapper";
import SectionHeading from "@/components/ui/SectionHeading";
import FeatureCard from "@/components/ui/FeatureCard";
import AnimatedTerminal from "@/components/ui/AnimatedTerminal";
import CodeBlock from "@/components/ui/CodeBlock";
import { features, stats, siteConfig } from "@/lib/constants";

export default function HomePage() {
  return (
    <PageWrapper>
      {/* ── Hero ──────────────────────────────────────── */}
      <section className="relative overflow-hidden">
        <div className="mx-auto max-w-6xl px-6 pt-20 pb-16 sm:pt-28 sm:pb-24">
          <div className="flex flex-col items-center text-center">
            {/* Logo */}
            <motion.div
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5 }}
              className="mb-8"
            >
              <div className="inline-flex items-center justify-center w-20 h-20 rounded-2xl bg-primary text-white font-heading font-bold text-2xl shadow-lg shadow-primary/20">
                BT
              </div>
            </motion.div>

            {/* Badge */}
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.15 }}
            >
              <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full border border-border bg-card text-sm text-secondary mb-6">
                <span className="w-1.5 h-1.5 rounded-full bg-primary animate-pulse" />
                v{siteConfig.version} — Now available on PyPI
              </span>
            </motion.div>

            {/* Title */}
            <motion.h1
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.25 }}
              className="text-5xl sm:text-6xl lg:text-7xl font-bold text-foreground mb-4 tracking-tight"
            >
              Brave Trace
            </motion.h1>

            {/* Subtitle */}
            <motion.p
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.35 }}
              className="text-lg sm:text-xl text-primary font-heading font-medium mb-6"
            >
              Network Route Intelligence CLI
            </motion.p>

            {/* Description */}
            <motion.p
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.45 }}
              className="text-secondary text-lg leading-relaxed max-w-2xl mb-10"
            >
              Fast, beautiful, cross-platform command line tool for traceroute,
              ASN lookup, reverse DNS, ISP identification, and intelligent route
              analysis.
            </motion.p>

            {/* CTA Buttons */}
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.55 }}
              className="flex flex-col sm:flex-row items-center gap-4"
            >
              <Link
                href="/installation"
                className="inline-flex items-center gap-2 rounded-xl bg-primary px-6 py-3 text-base font-medium text-white transition-all hover:bg-primary-hover hover:shadow-lg hover:shadow-primary/20"
              >
                <Download size={18} />
                Install Now
              </Link>
              <a
                href={siteConfig.github}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 rounded-xl border border-border bg-card px-6 py-3 text-base font-medium text-foreground transition-all hover:border-primary/30 hover:bg-card-hover"
              >
                <GithubIcon size={18} />
                View on GitHub
              </a>
            </motion.div>
          </div>
        </div>
      </section>

      {/* ── Animated Terminal ─────────────────────────── */}
      <section className="py-8 sm:py-16">
        <div className="mx-auto max-w-6xl px-6">
          <AnimatedTerminal />
        </div>
      </section>

      {/* ── Features ──────────────────────────────────── */}
      <section className="py-20 sm:py-28">
        <div className="mx-auto max-w-6xl px-6">
          <SectionHeading
            badge="Features"
            title="Everything you need for route intelligence"
            description="A comprehensive toolkit for analyzing network paths, identifying infrastructure, and understanding route topology."
          />
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
            {features.map((feature, i) => (
              <FeatureCard key={feature.title} {...feature} index={i} />
            ))}
          </div>
        </div>
      </section>

      {/* ── Installation Preview ──────────────────────── */}
      <section className="py-20 sm:py-28 bg-card/40">
        <div className="mx-auto max-w-6xl px-6">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5 }}
            >
              <SectionHeading
                badge="Quick Start"
                title="Up and running in seconds"
                description="Install from PyPI and start tracing routes immediately. No configuration needed."
                align="left"
              />
              <div className="flex flex-col gap-3">
                <Link
                  href="/installation"
                  className="inline-flex items-center gap-2 text-primary hover:text-primary-hover transition-colors font-medium"
                >
                  View full installation guide
                  <ArrowRight size={16} />
                </Link>
              </div>
            </motion.div>
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: 0.15 }}
              className="space-y-4"
            >
              <CodeBlock code="pip install brave-trace" language="bash" />
              <CodeBlock
                code="brave-trace trace 8.8.8.8"
                language="bash"
              />
            </motion.div>
          </div>
        </div>
      </section>

      {/* ── Stats ─────────────────────────────────────── */}
      <section className="py-20 sm:py-28">
        <div className="mx-auto max-w-6xl px-6">
          <SectionHeading
            badge="Project"
            title="Built for developers"
            description="Designed to be fast, reliable, and easy to integrate into your workflow."
          />
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-5">
            {stats.map((stat, i) => (
              <motion.div
                key={stat.label}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.4, delay: i * 0.1 }}
                className="rounded-2xl border border-border bg-card p-6 text-center transition-all hover:border-primary/20"
              >
                <p className="text-3xl sm:text-4xl font-heading font-bold text-primary mb-2">
                  {stat.value}
                </p>
                <p className="text-sm text-secondary">{stat.label}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Open Source ────────────────────────────────── */}
      <section className="py-20 sm:py-28 bg-card/40">
        <div className="mx-auto max-w-6xl px-6">
          <div className="rounded-2xl border border-border bg-card p-8 sm:p-12 text-center">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5 }}
            >
              <div className="inline-flex items-center justify-center w-14 h-14 rounded-2xl bg-primary/10 text-primary mb-6">
                <Heart size={28} />
              </div>
              <h2 className="text-3xl sm:text-4xl font-bold text-foreground mb-4">
                Open Source
              </h2>
              <p className="text-secondary text-lg leading-relaxed max-w-2xl mx-auto mb-4">
                Brave Trace is open source and released under the MIT License.
                Contributions, issues, and feature requests are welcome.
              </p>
              <p className="text-secondary text-base leading-relaxed max-w-2xl mx-auto mb-8">
                While anyone is free to use, modify, and improve this project,
                a small attribution to{" "}
                <span className="font-semibold text-foreground">
                  Pratik Rajput
                </span>
                , the original creator of Brave Trace, is greatly appreciated as
                a gesture of recognition.
              </p>
              <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
                <a
                  href={siteConfig.github}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2 rounded-xl bg-foreground px-6 py-3 text-base font-medium text-white transition-all hover:bg-foreground/90"
                >
                  <GithubIcon size={18} />
                  Star on GitHub
                </a>
                <Link
                  href="/contributing"
                  className="inline-flex items-center gap-2 rounded-xl border border-border px-6 py-3 text-base font-medium text-foreground transition-all hover:border-primary/30 hover:bg-card-hover"
                >
                  <Shield size={18} />
                  Contributing Guide
                </Link>
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* ── CTA ───────────────────────────────────────── */}
      <section className="py-20 sm:py-28">
        <div className="mx-auto max-w-6xl px-6 text-center">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5 }}
          >
            <div className="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-primary/10 text-primary mb-6">
              <Zap size={24} />
            </div>
            <h2 className="text-3xl sm:text-4xl font-bold text-foreground mb-4">
              Ready to trace?
            </h2>
            <p className="text-secondary text-lg leading-relaxed max-w-xl mx-auto mb-8">
              Install Brave Trace and start analyzing network routes in seconds.
            </p>
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
              <Link
                href="/installation"
                className="inline-flex items-center gap-2 rounded-xl bg-primary px-6 py-3 text-base font-medium text-white transition-all hover:bg-primary-hover hover:shadow-lg hover:shadow-primary/20"
              >
                <Terminal size={18} />
                Get Started
                <ArrowRight size={16} />
              </Link>
              <Link
                href="/docs"
                className="inline-flex items-center gap-2 text-secondary hover:text-foreground transition-colors font-medium"
              >
                Read the documentation
                <ArrowRight size={16} />
              </Link>
            </div>
          </motion.div>
        </div>
      </section>
    </PageWrapper>
  );
}
