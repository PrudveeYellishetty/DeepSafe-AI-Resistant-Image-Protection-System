"use client";

import Link from "next/link";
import { Shield, Menu } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useState } from "react";

export function Navbar() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <nav className="fixed top-0 w-full z-50 bg-background/80 backdrop-blur-md border-b">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link href="/" className="flex items-center space-x-2 group">
            <Shield className="w-8 h-8 text-primary group-hover:scale-110 transition-transform" />
            <span className="text-xl font-bold gradient-text">DeepSafe</span>
          </Link>

          {/* Desktop Nav */}
          <div className="hidden md:flex items-center space-x-8">
            <Link href="/" className="text-sm font-medium hover:text-primary transition">
              Home
            </Link>
            <Link href="/upload" className="text-sm font-medium hover:text-primary transition">
              Protect Image
            </Link>
            <Link href="/verify" className="text-sm font-medium hover:text-primary transition">
              Verify
            </Link>
            <Link href="/dashboard" className="text-sm font-medium hover:text-primary transition">
              Dashboard
            </Link>
            <Button asChild>
              <Link href="/upload">Get Started</Link>
            </Button>
          </div>

          {/* Mobile Menu Button */}
          <button
            className="md:hidden p-2"
            onClick={() => setIsOpen(!isOpen)}
          >
            <Menu className="w-6 h-6" />
          </button>
        </div>

        {/* Mobile Nav */}
        {isOpen && (
          <div className="md:hidden py-4 space-y-4">
            <Link href="/" className="block text-sm font-medium hover:text-primary transition">
              Home
            </Link>
            <Link href="/upload" className="block text-sm font-medium hover:text-primary transition">
              Protect Image
            </Link>
            <Link href="/verify" className="block text-sm font-medium hover:text-primary transition">
              Verify
            </Link>
            <Link href="/dashboard" className="block text-sm font-medium hover:text-primary transition">
              Dashboard
            </Link>
            <Button asChild className="w-full">
              <Link href="/upload">Get Started</Link>
            </Button>
          </div>
        )}
      </div>
    </nav>
  );
}
