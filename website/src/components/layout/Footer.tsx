import Link from "next/link";
import { ExternalLink, Heart } from "lucide-react";
import { GithubIcon } from "@/components/ui/icons";
import { siteConfig, navLinks, navSecondaryLinks } from "@/lib/constants";

export default function Footer() {
  return (
    <footer className="border-t border-border bg-card/50">
      <div className="mx-auto max-w-6xl px-6 py-16">
        <div className="grid grid-cols-1 gap-10 sm:grid-cols-2 lg:grid-cols-4">
          {/* Brand */}
          <div className="sm:col-span-2 lg:col-span-1">
            <Link href="/" className="flex items-center gap-2.5 mb-4">
              <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary text-white font-heading font-bold text-sm">
                BT
              </div>
              <span className="font-heading text-lg font-bold text-foreground">
                {siteConfig.name}
              </span>
            </Link>
            <p className="text-sm text-secondary leading-relaxed max-w-xs">
              Network Route Intelligence CLI. Fast, beautiful, cross-platform
              traceroute analysis.
            </p>
          </div>

          {/* Navigation */}
          <div>
            <h4 className="font-heading text-sm font-semibold text-foreground mb-4">
              Navigation
            </h4>
            <ul className="space-y-2.5">
              {navLinks.map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="text-sm text-secondary hover:text-primary transition-colors"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources */}
          <div>
            <h4 className="font-heading text-sm font-semibold text-foreground mb-4">
              Resources
            </h4>
            <ul className="space-y-2.5">
              {navSecondaryLinks.map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="text-sm text-secondary hover:text-primary transition-colors"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Links */}
          <div>
            <h4 className="font-heading text-sm font-semibold text-foreground mb-4">
              Project
            </h4>
            <ul className="space-y-2.5">
              <li>
                <a
                  href={siteConfig.github}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1.5 text-sm text-secondary hover:text-primary transition-colors"
                >
                  <GithubIcon size={14} />
                  GitHub
                </a>
              </li>
              <li>
                <a
                  href={siteConfig.pypi}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1.5 text-sm text-secondary hover:text-primary transition-colors"
                >
                  <ExternalLink size={14} />
                  PyPI
                </a>
              </li>
              <li>
                <span className="text-sm text-secondary">
                  {siteConfig.license} License
                </span>
              </li>
            </ul>
          </div>
        </div>

        {/* Bottom bar */}
        <div className="mt-12 pt-8 border-t border-border flex flex-col sm:flex-row items-center justify-between gap-4">
          <p className="text-sm text-secondary">
            © {new Date().getFullYear()} {siteConfig.name}. Open Source.
          </p>
          <p className="text-sm text-secondary flex items-center gap-1.5">
            Created with <Heart size={14} className="text-primary" /> by{" "}
            <a
              href={siteConfig.github}
              target="_blank"
              rel="noopener noreferrer"
              className="font-medium text-foreground hover:text-primary transition-colors"
            >
              {siteConfig.author}
            </a>
          </p>
        </div>
      </div>
    </footer>
  );
}
