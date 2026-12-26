import europeanWeddingSets from './blog/10-popular-cake-knife-and-server-sets-in-europe.json';
import dishwasherDraft from './blog/are-cake-knife-and-server-sets-dishwasher-safe.json';
import cakeSlicingArticle from './blog/best-knife-for-slicing-cake.json';
import buyerGuide from './blog/cake-knife-and-server-set-guide-for-buyer.json';
import designGuide from './blog/custom-cake-knife-and-server-set-design-guide.json';
import customWeddingQuotes from './blog/compare-custom-wedding-cake-knife-and-server-set-quotes.json';
import studdedQualityGuide from './blog/studded-cake-knife-and-server-set-quality-checklist.json';
import materialSelectionGuide from './blog/custom-cake-knife-server-material-selection.json';
import champagneSupplierGuide from './blog/custom-champagne-glass-supplier-guide.json';
import trumpetFluteLogoGuide from './blog/custom-trumpet-flute-champagne-glasses-logo-guide.json';
import bulkShippingGuide from './blog/reduce-bulk-cake-knife-server-set-shipping-costs.json';
import champagnePremiumGuide from './blog/champagne-glasses-premium-price.json';
import scratchedCakeGuide from './blog/why-did-cake-knife-and-server-set-arrive-scratched.json';
import bendingPreventionGuide from './blog/prevent-cake-knife-and-server-set-bending.json';
import skilledArtisansGuide from './blog/why-skilled-artisans-matter-in-making-cake-serving-sets.json';
import procurementPitfallsGuide from './blog/7-pitfalls-of-buying-custom-cake-knife-and-server-sets.json';
import weddingMeaningGuide from './blog/meaning-of-wedding-cake-knife-and-server-set.json';
import cakeKnifeCareGuide from './blog/how-to-care-for-a-handmade-custom-cake-knife-and-server-set.json';

export const blogCategories = [
  { id: 'champagne-glassware', label: 'Champagne Glassware' },
  { id: 'cake-knife-set', label: 'Cake Knife Set' },
] as const;

type BlogCategory = typeof blogCategories[number]['id'];

interface BlogPost {
  slug: string;
  publishedAt: string;
  category: BlogCategory;
  title: string;
  cardTitle?: string;
  description: string;
  image?: string;
  imageWidth?: number;
  imageHeight?: number;
  alt?: string;
  heroImage?: string;
  heroAlt?: string;
  cardImagePosition?: string;
  seo?: { title: string; description: string; keywords: string; primaryKeyword: string };
  intro?: string[];
  introSubtitle?: string;
  introLinkText?: string;
  introLinkParagraph?: number;
  outro?: string[];
  showHeroDescription?: boolean;
  showProductCta?: boolean;
  introImage?: { src: string; alt: string; width: number; height: number; caption?: string };
  sections: { title: string; text: string; blocks?: { type: string; text?: string; parts?: { text: string; href?: string; strong?: boolean }[]; items?: string[]; headers?: string[]; rows?: string[][]; label?: string; src?: string; alt?: string; caption?: string; width?: number; height?: number; href?: string }[] }[];
  productUrl: string;
  productLabel: string;
}

export const blogPosts: BlogPost[] = [
  { ...europeanWeddingSets, category: 'cake-knife-set' },
  { ...dishwasherDraft, category: 'cake-knife-set' },
  {
    slug: 'how-to-care-for-a-handmade-custom-cake-knife-and-server-set',
    publishedAt: '2026-12-09T21:00:00+08:00',
    category: 'cake-knife-set',
    title: cakeKnifeCareGuide.title,
    cardTitle: 'Care for a Handmade Cake Knife & Server Set',
    description: 'Care instructions for stainless steel, silver plate, wood and acrylic. Help venue staff prevent damage and give buyers a care card they can use.',
    seo: {
      title: cakeKnifeCareGuide.title,
      description: 'Learn how to care for a handmade custom cake knife & server set. Reduce returns from tarnish and loose handles with washing and storage tips.',
      keywords: 'how to care for a handmade custom cake knife & server set',
      primaryKeyword: 'how to care for a handmade custom cake knife & server set',
    },
    image: '/images/blog/cake-knife-care/rhinestone-filled-cake-serving-set.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Cake knife and server with clear rhinestone-filled handles',
    introSubtitle: cakeKnifeCareGuide.introSubtitle,
    intro: cakeKnifeCareGuide.intro,
    introLinkText: 'custom cake knife and server set',
    introLinkParagraph: 1,
    introImage: {
      src: '/images/blog/cake-serving-set-factory.webp',
      alt: 'Sleeved cake knives and servers on a YQ workbench',
      width: 600,
      height: 450,
    },
    sections: cakeKnifeCareGuide.sections,
    showHeroDescription: false,
    showProductCta: false,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'meaning-of-cake-knife-and-server-at-weddings',
    publishedAt: '2026-12-09T12:00:00+08:00',
    category: 'cake-knife-set',
    title: weddingMeaningGuide.title,
    description: 'Learn the meaning of a cake knife and server at weddings and what buyers should confirm about materials, engraving, storage and repeat use.',
    seo: {
      title: 'The Meaning of a Cake Knife and Server at Weddings',
      description: 'Learn the meaning of a cake knife and server at weddings and what buyers should confirm about materials, engraving and storage.',
      keywords: 'meaning of a cake knife and server at weddings',
      primaryKeyword: 'meaning of a cake knife and server at weddings',
    },
    image: '/images/blog/wedding-meaning/wedding-cake-knife-server-hero.webp',
    imageWidth: 600,
    imageHeight: 400,
    alt: 'Personalized wedding cake knife and server set',
    cardImagePosition: '60% center',
    introSubtitle: weddingMeaningGuide.introSubtitle,
    intro: weddingMeaningGuide.intro,
    sections: weddingMeaningGuide.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: '7-pitfalls-of-buying-custom-cake-knife-and-server-sets',
    publishedAt: '2026-12-04T12:00:00+08:00',
    category: 'cake-knife-set',
    title: procurementPitfallsGuide.title,
    description: 'Explore 7 pitfalls of buying custom cake knife and server sets with practical checks for product quality and clear branding, packaging and contract terms.',
    seo: {
      title: '7 Pitfalls of Buying Custom Cake Knife and Server Sets',
      description: 'Explore 7 pitfalls of buying custom cake knife and server sets with practical checks for product quality and clear branding, packaging and contract terms.',
      keywords: '7 pitfalls of buying custom cake knife and server sets, custom cake knife and server sets, cake serving set quality inspection, engraved cake knife sets, cake knife gift packaging',
      primaryKeyword: '7 pitfalls of buying custom cake knife and server sets',
    },
    image: '/images/blog/yq-custom-cake-knife-server-set-600.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Silver-tone cake knife and server with sparkling handles on a dark background',
    intro: procurementPitfallsGuide.intro,
    sections: procurementPitfallsGuide.sections,
    showHeroDescription: false,
    showProductCta: false,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'why-skilled-artisans-matter-in-making-cake-serving-sets',
    publishedAt: '2026-12-03T12:00:00+08:00',
    category: 'cake-knife-set',
    title: skilledArtisansGuide.title,
    description: 'Experienced assembly staff help keep joints secure, batches consistent and rework under control. See how YQGlasses applies over ten years of experience on its own hand assembly line.',
    seo: {
      title: 'Why Skilled Artisans Matter in Making Cake Serving Sets',
      description: "Why Skilled Artisans Matter in Making Cake Serving Sets: how YQGlasses' experienced assembly team helps prevent loose joints, rework and batch variation.",
      keywords: 'Why Skilled Artisans Matter in Making Cake Serving Sets',
      primaryKeyword: 'Why Skilled Artisans Matter in Making Cake Serving Sets',
    },
    image: '/images/blog/cake-serving-set-white-filled-handles.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Cake serving set with white rhinestone-filled handles',
    introSubtitle: skilledArtisansGuide.introSubtitle,
    intro: skilledArtisansGuide.intro,
    introLinkText: 'cake knife and server sets',
    sections: skilledArtisansGuide.sections,
    showHeroDescription: true,
    showProductCta: true,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'prevent-cake-knife-and-server-set-bending',
    publishedAt: '2026-11-17T12:00:00+08:00',
    category: 'cake-knife-set',
    title: bendingPreventionGuide.title,
    cardTitle: 'How to Prevent Cake Knife and Server Set Bending',
    description: 'Prevent cake knife and server set bending during shipping and use. Explore packing tips and YQ’s successful delivery to a South African customer.',
    seo: {
      title: 'Prevent Cake Knife and Server Set Bending',
      description: 'Prevent cake knife and server set bending during shipping and use. Explore packing tips and YQ’s successful delivery to a South African customer.',
      keywords: 'prevent cake knife and server set bending',
      primaryKeyword: 'prevent cake knife and server set bending',
    },
    image: '/images/blog/prevent-bending-featured.webp',
    imageWidth: 531,
    imageHeight: 600,
    alt: 'Side view of a cake server with a visibly bent metal working end and a clear sparkling handle',
    cardImagePosition: 'center 15%',
    introSubtitle: bendingPreventionGuide.introSubtitle,
    intro: bendingPreventionGuide.intro,
    introLinkText: 'custom cake knife and server sets',
    introLinkParagraph: 1,
    sections: bendingPreventionGuide.sections,
    showHeroDescription: false,
    showProductCta: false,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'why-did-cake-knife-and-server-set-arrive-scratched',
    publishedAt: '2026-11-10T12:00:00+08:00',
    category: 'cake-knife-set',
    title: scratchedCakeGuide.title,
    cardTitle: 'Why Cake Knife and Server Sets Arrive Scratched',
    description: 'Why Did Cake Knife and Server Set Arrive Scratched? Learn the causes, how to resolve damage and ways to prevent scratches in future orders.',
    seo: {
      title: 'Why Did Cake Knife and Server Set Arrive Scratched?',
      description: 'Why Did Cake Knife and Server Set Arrive Scratched? Learn the causes, how to resolve damage and ways to prevent scratches in future orders.',
      keywords: 'Why Did Cake Knife and Server Set Arrive Scratched?',
      primaryKeyword: 'Why Did Cake Knife and Server Set Arrive Scratched?',
    },
    intro: scratchedCakeGuide.intro,
    introLinkText: 'cake knife and server set',
    introImage: scratchedCakeGuide.introImage,
    sections: scratchedCakeGuide.sections,
    showHeroDescription: false,
    showProductCta: false,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'what-makes-champagne-glasses-worth-more',
    publishedAt: '2026-11-10T12:00:00+08:00',
    category: 'champagne-glassware',
    title: champagnePremiumGuide.title,
    description: 'What Makes Champagne Glasses Worth More? Discover how design, gifting and brand trust shape value and how to test premium pricing before launch.',
    image: '/images/blog/champagne-glasses-premium-product.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Two champagne flutes with silver-tone and rose-gold-tone stems and studded heart details',
    seo: {
      title: 'What Makes Champagne Glasses Worth More?',
      description: 'What Makes Champagne Glasses Worth More? Discover how design, gifting and brand trust shape value and how to test premium pricing before launch.',
      keywords: 'What Makes Champagne Glasses Worth',
      primaryKeyword: 'What Makes Champagne Glasses Worth',
    },
    intro: champagnePremiumGuide.intro,
    sections: champagnePremiumGuide.sections,
    showHeroDescription: false,
    showProductCta: false,
    productUrl: '/personalized-champagne-glasses/',
    productLabel: 'Explore personalized champagne glasses',
  },
  {
    slug: 'reduce-bulk-cake-knife-server-set-shipping-costs',
    publishedAt: '2026-11-09T22:15:00+08:00',
    category: 'cake-knife-set',
    title: bulkShippingGuide.title,
    description: bulkShippingGuide.intro[0],
    image: '/images/blog/cake-knife-server-foam-box.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Cake knife and server in a foam-lined gift box',
    seo: {
      title: 'Cut Bulk Cake Knife and Server Set Shipping Costs',
      description: 'Cut bulk cake knife and server set shipping costs by optimizing gift box size, foam thickness and carton packing while keeping products protected.',
      keywords: 'Cut Bulk Cake Knife and Server Set Shipping Costs',
      primaryKeyword: 'Cut Bulk Cake Knife and Server Set Shipping Costs',
    },
    intro: bulkShippingGuide.intro,
    introLinkText: 'cake knife and server set',
    sections: bulkShippingGuide.sections,
    outro: bulkShippingGuide.outro,
    showHeroDescription: false,
    showProductCta: false,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore cake knife and server sets',
  },
  {
    slug: 'custom-champagne-glass-supplier-guide',
    publishedAt: '2026-11-02T12:00:00+08:00',
    category: 'champagne-glassware',
    title: champagneSupplierGuide.title,
    description: 'Compare quality, customization, samples, pricing, lead times, packaging and shipping before placing a custom champagne glass order.',
    seo: {
      title: 'Choose the Right Custom Champagne Glass Supplier',
      description: 'Choose your custom champagne glass supplier with confidence. Compare samples and quality, then confirm customization details, full costs and delivery terms.',
      keywords: 'custom champagne glass supplier',
      primaryKeyword: 'custom champagne glass supplier',
    },
    image: '/images/blog/yq-metal-stem-champagne-flute.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'YQ GLASSES champagne flute with a gold-finished studded zinc alloy stem',
    intro: champagneSupplierGuide.intro,
    sections: champagneSupplierGuide.sections,
    productUrl: '/personalized-champagne-glasses/',
    productLabel: 'Explore personalized champagne glasses',
  },
  {
    slug: 'custom-trumpet-flute-champagne-glasses-logo-guide',
    publishedAt: '2026-11-04T12:00:00+08:00',
    category: 'champagne-glassware',
    title: trumpetFluteLogoGuide.title,
    cardTitle: 'Logo Tips for Custom Trumpet Champagne Flutes',
    description: 'Plan a standout logo for Custom Trumpet Flute Champagne Glasses.',
    seo: {
      title: 'Custom Trumpet Flute Champagne Glasses Logo Dos & Don’ts',
      description: 'Custom Trumpet Flute Champagne Glasses Logo Dos & Don’ts: Plan artwork, decoration and sample checks for YQ’s handmade metal stems.',
      keywords: 'Custom Trumpet Flute Champagne Glasses Logo Dos & Don’ts',
      primaryKeyword: 'Custom Trumpet Flute Champagne Glasses Logo Dos & Don’ts',
    },
    image: '/images/blog/custom-trumpet-flute-logo-studio-600.webp',
    imageWidth: 480,
    imageHeight: 600,
    alt: 'Illustrative studio display of YQ GLASSES champagne flutes with decorative metal stems and logo branding',
    cardImagePosition: 'center 32%',
    intro: trumpetFluteLogoGuide.intro,
    sections: trumpetFluteLogoGuide.sections,
    productUrl: '/trumpet-flute-champagne-glasses/',
    productLabel: 'Explore Trumpet Flute Champagne Glasses',
  },
  {
    slug: 'compare-custom-wedding-cake-knife-and-server-set-quotes',
    publishedAt: '2026-11-07T14:17:31+08:00',
    category: 'cake-knife-set',
    title: customWeddingQuotes.title,
    cardTitle: 'Compare Custom Wedding Cake Knife Set Quotes',
    description: 'A practical guide to comparing custom wedding cake knife and server set quotes.',
    seo: {
      title: 'Compare Custom Wedding Cake Knife and Server Set Quotes',
      description: 'Compare Custom Wedding Cake Knife and Server Set Quotes with a guide to specs, samples, customization and landed costs.',
      keywords: 'Compare Custom Wedding Cake Knife and Server Set Quotes',
      primaryKeyword: 'Compare Custom Wedding Cake Knife and Server Set Quotes',
    },
    image: '/images/blog/custom-cake-knife-server-photo.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Stainless steel cake knife and server with decorative handles',
    intro: customWeddingQuotes.intro,
    introLinkText: 'wedding cake knife and server set',
    sections: customWeddingQuotes.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'studded-cake-knife-and-server-set-quality-checklist',
    publishedAt: '2026-11-01T12:08:38+08:00',
    category: 'cake-knife-set',
    title: studdedQualityGuide.title,
    cardTitle: 'Quality Checklist for Studded Cake Knife Sets',
    description: 'Inspect materials, decorative accents, performance and packaging before approving a bulk order.',
    seo: {
      title: 'Studded Cake Knife and Server Set Quality Checklist',
      description: 'Use the Studded Cake Knife and Server Set Quality Checklist for bulk approval. Check materials and accent attachment, performance, finish and packaging.',
      keywords: 'Studded Cake Knife and Server Set Quality Checklist',
      primaryKeyword: 'Studded Cake Knife and Server Set Quality Checklist',
    },
    image: '/images/blog/studded-quality-four-piece-photo.webp',
    imageWidth: 500,
    imageHeight: 500,
    alt: 'Silver and gold cake knife and server sets with sparkling studded handles on a woven mat',
    intro: studdedQualityGuide.intro,
    introLinkText: 'studded cake knife and server set',
    sections: studdedQualityGuide.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'custom-cake-knife-server-material-selection',
    publishedAt: '2026-11-07T16:52:50+08:00',
    category: 'cake-knife-set',
    title: materialSelectionGuide.title,
    cardTitle: 'How to Choose Cake Knife and Server Set Materials',
    description: 'Choose cake knife and server set materials by use, market and budget. See how YQ’s hand-set rhinestones and rhinestone-filled handles shape design options.',
    seo: {
      title: 'Choose Cake Knife and Server Set Materials',
      description: 'Choose cake knife and server set materials by use, market and budget. See how YQ’s hand-set rhinestones and rhinestone-filled handles shape design options.',
      keywords: 'cake knife and server set materials',
      primaryKeyword: 'cake knife and server set materials',
    },
    image: '/images/blog/cake-knife-server-material-selection-hero.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Cake knife and server with crystal-filled transparent handles on a black background',
    intro: materialSelectionGuide.intro,
    sections: materialSelectionGuide.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'custom-cake-knife-and-server-set-design-guide',
    publishedAt: '2026-11-01T11:17:46+08:00',
    category: 'cake-knife-set',
    title: designGuide.title,
    description: 'Plan the construction, tooling and branded details of a custom cake knife and server set.',
    seo: {
      title: 'Design Guide of Custom Cake Knife and Server Set',
      description: 'Create a custom collection with our Design Guide of Custom Cake Knife and Server Set. Explore construction, tooling, studded details and packaging.',
      keywords: 'Design guide of Custom Cake Knife and Server Set',
      primaryKeyword: 'Design guide of Custom Cake Knife and Server Set',
    },
    image: '/images/blog/custom-cake-knife-server-photo.webp',
    imageWidth: 600,
    imageHeight: 600,
    alt: 'Stainless steel cake knife and server with studded handles on a black background',
    intro: designGuide.intro,
    sections: designGuide.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'cake-knife-and-server-set-guide-for-buyer',
    publishedAt: '2026-10-29T10:58:27+08:00',
    category: 'cake-knife-set',
    title: buyerGuide.title,
    description: 'Plan your custom set with a practical guide to design options, quality checks and purchasing.',
    seo: {
      title: 'Cake Knife and Server Set Guide for Smart Buyers',
      description: 'This cake knife and server set guide covers custom designs and packaging plus quality checks and pricing to help buyers plan bulk orders.',
      keywords: 'cake knife and server set guide, custom cake knife and server set, cake serving set buyer guide, wholesale cake knife set',
      primaryKeyword: 'cake knife and server set guide',
    },
    image: buyerGuide.introImage.src,
    imageWidth: buyerGuide.introImage.width,
    imageHeight: buyerGuide.introImage.height,
    alt: buyerGuide.introImage.alt,
    intro: buyerGuide.intro,
    introImage: buyerGuide.introImage,
    sections: buyerGuide.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
  {
    slug: 'best-knife-for-slicing-cake',
    publishedAt: '2026-10-29T09:38:04+08:00',
    category: 'cake-knife-set',
    title: cakeSlicingArticle.title,
    cardTitle: 'What’s the Best Knife for Slicing Cake?',
    description: 'Choose a knife for your cake’s texture and explore matching servers and custom set options.',
    seo: {
      title: 'Best Knife for Slicing Cake: A Practical Guide',
      description: 'Find the best knife for slicing cake by texture and learn how cake servers and custom set details improve serving and presentation.',
      keywords: 'best knife for slicing cake, cake knife and server set, serrated cake knife, custom cake knife set',
      primaryKeyword: 'best knife for slicing cake',
    },
    image: '/images/blog/cake-slicing-knife-and-servers-oh42046.webp',
    imageWidth: 372,
    imageHeight: 372,
    alt: 'A cake knife and two cake servers with sparkling decorative handles on a woven mat and wooden table',
    intro: cakeSlicingArticle.intro,
    introImage: { src: '/images/blog/cake-slicing-document-production.webp', alt: 'Cake knives and servers in protective sleeves on a production workbench', width: 393, height: 393 },
    sections: cakeSlicingArticle.sections,
    productUrl: '/cake-knife-server-sets/',
    productLabel: 'Explore custom cake knife and server sets',
  },
];
