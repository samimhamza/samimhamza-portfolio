import rehypePrism from '@mapbox/rehype-prism'
import nextMDX from '@next/mdx'
import remarkGfm from 'remark-gfm'

/** @type {import('next').NextConfig} */
const nextConfig = {
  pageExtensions: ['js', 'jsx', 'ts', 'tsx', 'mdx'],
  async redirects() {
    return [
      {
        source: '/cv',
        destination: '/cv.pdf',
        permanent: false,
      },
      {
        source: '/skill',
        destination: '/skills',
        permanent: true,
      },
      {
        source: '/articles',
        destination: '/projects',
        permanent: false,
      },
      {
        source: '/articles/:path*',
        destination: '/projects',
        permanent: false,
      },
      {
        source: '/blog',
        destination: '/',
        permanent: false,
      },
    ]
  },
}

const withMDX = nextMDX({
  extension: /\.mdx?$/,
  options: {
    remarkPlugins: [remarkGfm],
    rehypePlugins: [rehypePrism],
  },
})

export default withMDX(nextConfig)
