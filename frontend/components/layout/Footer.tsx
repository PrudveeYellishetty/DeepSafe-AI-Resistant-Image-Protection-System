"use client";

import { Shield, Github, Twitter, Mail } from "lucide-react";
import Link from "next/link";

export function Footer() {
  return (
    <footer className="bg-muted/50 border-t">
      <div className="container mx-auto px-4 py-12">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          {/* Brand */}
          <div className="space-y-4">
            <div className="flex items-center space-x-2">
              <Shield className="w-6 h-6 text-primary" />
              <span className="font-bold text-lg">DeepSafe</span>
            </div>
            <p className="text-sm text-muted-foreground">
              AI-Resistant Image Protection System. Protect your photos from deepfakes and unauthorized AI usage.
            </p>
          </div>

          {/* Links */}
          <div>
            <h3 className="font-semibold mb-4">Product</h3>
            <div className="space-y-2">
              <Link href="/upload" className="block text-sm text-muted-foreground hover:text-primary transition">
                Protect Image
              </Link>
              <Link href="/verify" className="block text-sm text-muted-foreground hover:text-primary transition">
                Verify Image
              </Link>
              <Link href="/dashboard" className="block text-sm text-muted-foreground hover:text-primary transition">
                Dashboard
              </Link>
            </div>
          </div>

          {/* Resources */}
          <div>
            <h3 className="font-semibold mb-4">Resources</h3>
            <div className="space-y-2">
              <Link href="#" className="block text-sm text-muted-foreground hover:text-primary transition">
                Documentation
              </Link>
              <Link href="#" className="block text-sm text-muted-foreground hover:text-primary transition">
                API Reference
              </Link>
              <Link href="#" className="block text-sm text-muted-foreground hover:text-primary transition">
                Support
              </Link>
            </div>
          </div>

          {/* Social */}
          <div>
            <h3 className="font-semibold mb-4">Connect</h3>
            <div className="flex space-x-4">
              <a href="#" className="text-muted-foreground hover:text-primary transition">
                <Github className="w-5 h-5" />
              </a>
              <a href="#" className="text-muted-foreground hover:text-primary transition">
                <Twitter className="w-5 h-5" />
              </a>
              <a href="#" className="text-muted-foreground hover:text-primary transition">
                <Mail className="w-5 h-5" />
              </a>
            </div>
          </div>
        </div>

        <div className="mt-12 pt-8 border-t text-center text-sm text-muted-foreground">
          © 2025 DeepSafe. All rights reserved.
        </div>
      </div>
    </footer>
  );
}
