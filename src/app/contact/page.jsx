import Link from 'next/link'

import { SimpleLayout } from '@/components/SimpleLayout'
import { personalInfo } from '@/data/portfolio'

export const metadata = {
  title: 'Contact',
  description:
    'Contact Ahmad Samim Hamza — Applied AI / Software Engineer based in Jyväskylä, Finland, open to full-time, trainee, and part-time roles.',
}

const channels = [
  {
    label: 'Email',
    value: 'samim.hamza7@gmail.com',
    href: personalInfo.links.email,
  },
  {
    label: 'LinkedIn',
    value: 'linkedin.com/in/ahmadsamimhamza',
    href: personalInfo.links.linkedin,
  },
  {
    label: 'GitHub',
    value: 'github.com/samimhamza',
    href: personalInfo.links.github,
  },
]

export default function Contact() {
  return (
    <SimpleLayout
      title="Contact"
      intro="I'm based in Jyväskylä, Finland, and open to full-time, trainee, and part-time roles. I can relocate within Finland, and no employer sponsorship is needed. The fastest way to reach me is email."
    >
      <ul className="grid grid-cols-1 gap-6 sm:grid-cols-3">
        {channels.map((channel) => (
          <li
            key={channel.label}
            className="rounded-2xl border border-zinc-100 p-6 dark:border-zinc-700/40 dark:bg-zinc-900/20"
          >
            <h2 className="text-sm font-semibold text-zinc-900 dark:text-zinc-100">
              {channel.label}
            </h2>
            <Link
              href={channel.href}
              target={channel.href.startsWith('http') ? '_blank' : undefined}
              className="mt-2 block break-all text-sm font-medium text-teal-600 transition hover:text-teal-500 dark:text-teal-400 dark:hover:text-teal-300"
            >
              {channel.value}
            </Link>
          </li>
        ))}
      </ul>
      <p className="mt-10 text-sm text-zinc-600 dark:text-zinc-400">
        You can also{' '}
        <Link
          href="/cv"
          target="_blank"
          className="font-medium text-teal-600 transition hover:text-teal-500 dark:text-teal-400 dark:hover:text-teal-300"
        >
          download my CV
        </Link>{' '}
        or browse my{' '}
        <Link
          href="/projects"
          className="font-medium text-teal-600 transition hover:text-teal-500 dark:text-teal-400 dark:hover:text-teal-300"
        >
          projects
        </Link>
        .
      </p>
    </SimpleLayout>
  )
}
