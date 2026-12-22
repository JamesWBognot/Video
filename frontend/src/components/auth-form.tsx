"use client";
import { useMutation } from "@tanstack/react-query";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { api, queryClient } from "@/lib/api";
import { Button, Field, Input, Notice } from "./ui";
import { Logo } from "./logo";

export function AuthForm({ mode }: { mode: "login" | "signup" }) {
  const router = useRouter();
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const signup = mode === "signup";
  const go = useMutation({
    mutationFn: () => api(`/auth/${mode}`, "POST", signup ? form : { email: form.email, password: form.password }),
    onSuccess: () => { queryClient.clear(); router.replace(signup ? "/new" : "/"); },
    onError: () => {},
  });
  const set = (k: keyof typeof form) => (e: { target: { value: string } }) => setForm({ ...form, [k]: e.target.value });
  return (
    <main className="mx-auto flex min-h-dvh w-full max-w-sm flex-col justify-center px-6 py-12">
      <Logo className="mb-10" />
      <h1 className="text-2xl font-semibold">{signup ? "Make your first video" : "Welcome back"}</h1>
      <p className="mt-1.5 text-muted">{signup ? "Create an account. It works straight away, without any API keys." : "Sign in to your studio."}</p>
      <form className="mt-8 space-y-4" onSubmit={(e) => { e.preventDefault(); go.mutate(); }}>
        {signup && <Field label="Studio name">{(id) => <Input id={id} value={form.name} onChange={set("name")} autoComplete="organization" />}</Field>}
        <Field label="Email">{(id) => <Input id={id} type="email" required value={form.email} onChange={set("email")} autoComplete="email" />}</Field>
        <Field label="Password" hint={signup ? "At least 10 characters." : undefined}>
          {(id) => <Input id={id} type="password" required minLength={signup ? 10 : 1} value={form.password} onChange={set("password")} autoComplete={signup ? "new-password" : "current-password"} />}
        </Field>
        {go.error && <Notice tone="bad">{go.error.message}</Notice>}
        <Button type="submit" variant="primary" size="lg" className="w-full" busy={go.isPending}>{signup ? "Create account" : "Sign in"}</Button>
      </form>
      <p className="mt-6 text-muted">
        {signup ? "Already have an account? " : "New here? "}
        <Link className="font-medium text-fg underline decoration-line-strong underline-offset-4 hover:decoration-fg" href={signup ? "/login" : "/signup"}>{signup ? "Sign in" : "Create an account"}</Link>
      </p>
    </main>
  );
}
