"use client";

import { Switch } from "@/components/ui/switch";
import { Eye, Shield, Droplets, FileCheck } from "lucide-react";

interface ProtectionOptions {
  fawkes: boolean;
  photoguard: boolean;
  watermark: boolean;
  c2pa: boolean;
  fawkes_mode: "low" | "mid" | "high";
  photoguard_mode: "low" | "high";
  watermark_strength: number;
}

interface ProtectionTogglesProps {
  options: ProtectionOptions;
  setOptions: (options: ProtectionOptions) => void;
}

export function ProtectionToggles({ options, setOptions }: ProtectionTogglesProps) {
  return (
    <div className="space-y-6">
      {/* Fawkes */}
      <div className="flex items-start space-x-4 pb-4 border-b">
        <div className="w-10 h-10 rounded-lg bg-blue-500/10 flex items-center justify-center flex-shrink-0">
          <Eye className="w-5 h-5 text-blue-500" />
        </div>
        <div className="flex-1">
          <div className="flex items-center justify-between mb-2">
            <h3 className="font-semibold">Fawkes Cloaking</h3>
            <Switch
              checked={options.fawkes}
              onCheckedChange={(checked) => setOptions({ ...options, fawkes: checked })}
            />
          </div>
          <p className="text-sm text-muted-foreground mb-3">
            Protects facial features from recognition systems
          </p>
          {options.fawkes && (
            <div>
              <label className="text-xs font-medium">Strength:</label>
              <select
                value={options.fawkes_mode}
                onChange={(e) => setOptions({ ...options, fawkes_mode: e.target.value as any })}
                className="w-full mt-1 px-2 py-1 text-sm border rounded"
              >
                <option value="low">Low</option>
                <option value="mid">Medium</option>
                <option value="high">High</option>
              </select>
            </div>
          )}
        </div>
      </div>

      {/* PhotoGuard */}
      <div className="flex items-start space-x-4 pb-4 border-b">
        <div className="w-10 h-10 rounded-lg bg-purple-500/10 flex items-center justify-center flex-shrink-0">
          <Shield className="w-5 h-5 text-purple-500" />
        </div>
        <div className="flex-1">
          <div className="flex items-center justify-between mb-2">
            <h3 className="font-semibold">PhotoGuard Shield</h3>
            <Switch
              checked={options.photoguard}
              onCheckedChange={(checked) => setOptions({ ...options, photoguard: checked })}
            />
          </div>
          <p className="text-sm text-muted-foreground mb-3">
            Immunizes against AI image manipulation
          </p>
          {options.photoguard && (
            <div>
              <label className="text-xs font-medium">Mode:</label>
              <select
                value={options.photoguard_mode}
                onChange={(e) => setOptions({ ...options, photoguard_mode: e.target.value as any })}
                className="w-full mt-1 px-2 py-1 text-sm border rounded"
              >
                <option value="low">Low (Faster)</option>
                <option value="high">High (Stronger)</option>
              </select>
            </div>
          )}
        </div>
      </div>

      {/* Watermark */}
      <div className="flex items-start space-x-4 pb-4 border-b">
        <div className="w-10 h-10 rounded-lg bg-cyan-500/10 flex items-center justify-center flex-shrink-0">
          <Droplets className="w-5 h-5 text-cyan-500" />
        </div>
        <div className="flex-1">
          <div className="flex items-center justify-between mb-2">
            <h3 className="font-semibold">Invisible Watermark</h3>
            <Switch
              checked={options.watermark}
              onCheckedChange={(checked) => setOptions({ ...options, watermark: checked })}
            />
          </div>
          <p className="text-sm text-muted-foreground mb-3">
            Embeds hidden ownership markers
          </p>
          {options.watermark && (
            <div>
              <label className="text-xs font-medium">Strength: {options.watermark_strength}</label>
              <input
                type="range"
                min="0"
                max="100"
                value={options.watermark_strength}
                onChange={(e) => setOptions({ ...options, watermark_strength: parseInt(e.target.value) })}
                className="w-full mt-1"
              />
            </div>
          )}
        </div>
      </div>

      {/* C2PA */}
      <div className="flex items-start space-x-4">
        <div className="w-10 h-10 rounded-lg bg-green-500/10 flex items-center justify-center flex-shrink-0">
          <FileCheck className="w-5 h-5 text-green-500" />
        </div>
        <div className="flex-1">
          <div className="flex items-center justify-between mb-2">
            <h3 className="font-semibold">C2PA Provenance</h3>
            <Switch
              checked={options.c2pa}
              onCheckedChange={(checked) => setOptions({ ...options, c2pa: checked })}
            />
          </div>
          <p className="text-sm text-muted-foreground">
            Adds cryptographic proof of ownership
          </p>
        </div>
      </div>
    </div>
  );
}
