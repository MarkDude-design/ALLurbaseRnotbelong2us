// Images, captions, and designs from the existing kulay.love finished gallery.
const ideasUrl = "https://markdude-design.github.io/ALLurbaseRnotbelong2us/preview-sites/kulay/";
export const photoUrl = (file) => new URL("finished/assets/" + file, ideasUrl).href;

const bagHolder = "Grocery bag holder";
const hat = "Hat";
const eyeHat = "Eye hat";

const holdersTogether = ["bag-holders-together.jpg", "Two colorful crocheted holders for storing and reusing plastic grocery bags, laid together on red fabric", "Grocery bag holders together"];
const eyeHatsTogether = ["eye-hats-group.jpg", "Several of her crocheted eye hats together, including white, lavender, green, yellow, and green-and-white versions", "Eye hats together"];

export const designs = [
  {
    id: "cream-flower-holder",
    title: "Cream flower holder",
    category: bagHolder,
    swipe: { views: [{ photo: 0, rotation: -90, framing: { size: [1536, 864], window: [180, 85, 1230, 730] } }] },
    photos: [
      ["bag-holder-cream-textured.jpg", "Cream crocheted grocery bag holder with yellow and green textured details and a bag visible through its opening", "Detail"],
      holdersTogether,
    ],
  },
  {
    id: "tan-applique-holder",
    title: "Tan appliqué holder",
    category: bagHolder,
    swipe: { views: [{ photo: 0, rotation: -90 }] },
    photos: [
      ["bag-holder-tan-eyes.jpg", "Tan crocheted grocery bag holder with eye pieces placed on two circular appliqués and a plastic bag in the dispenser opening", "With eyes"],
      ["bag-holder-tan-without-eyes.jpg", "The same tan grocery bag holder with its circular appliqués shown without the eye pieces", "Without eyes"],
      holdersTogether,
    ],
  },
  {
    id: "green-curly-holder",
    title: "Green curly-trim holder",
    category: bagHolder,
    photos: [
      ["bag-holder-green-eyes-low.jpg", "Green crocheted grocery bag holder with yellow curly trim and googly eyes placed low on the body", "Eyes lower"],
      ["bag-holder-green-eyes-high.jpg", "The same green grocery bag holder with googly eyes placed near the top of the curly trim", "Eyes higher"],
      ["bag-holder-green-without-eyes.jpg", "The same green grocery bag holder without eyes, showing its curly yellow trim and bag opening", "Without eyes"],
      ["bag-holder-green-eyes-mid.jpg", "The same green grocery bag holder with googly eyes placed amid the curly yellow trim", "Another placement"],
      holdersTogether,
    ],
  },
  {
    id: "owl-hat",
    title: "Owl-inspired hat",
    category: hat,
    swipe: { layout: "side-by-side", views: [{ photo: 0 }, { photo: 1 }] },
    photos: [
      ["owl-inspired-hat-view-a.jpg", "Owl-inspired crocheted hat, one side with gray-white and coral-pink panels", "View one"],
      ["owl-inspired-hat-view-b.jpg", "Same owl-inspired crocheted hat, other side with lime-green and pink panels", "View two"],
    ],
  },
  {
    id: "velvet-mafia-hat",
    title: "The Velvet Mafia hat",
    category: hat,
    swipe: { layout: "stacked", views: [{ photo: 0 }, { photo: 2 }] },
    photos: [
      ["velvet-mafia-eyes.jpg", "Brightly striped crocheted Velvet Mafia hat laid flat, with eyes and lashes on the striped panel", "With eyes and lashes"],
      ["velvet-mafia-view-two.jpg", "Velvet Mafia hat laid flat, showing purple, pink, orange, yellow, green and black crochet without the eyes", "Another view"],
      ["velvet-mafia-view-three.jpg", "Velvet Mafia hat laid flat from the opposite direction, showing its rainbow color bands and black edging", "Color bands"],
    ],
  },
  {
    id: "white-eye-hat",
    title: "White hat with blue eyes",
    category: eyeHat,
    swipe: { views: [{ photo: 2 }] },
    photos: [
      ["white-eye-hat-brim-close.jpg", "White crocheted hat on a red background, with blue eyes and lashes placed on the folded brim", "Brim placement"],
      ["white-eye-hat-above-brim.jpg", "The same white crocheted hat with blue eyes and lashes placed above the folded brim", "Above the brim"],
      ["white-eye-hat-brim-wide.jpg", "The same white crocheted hat with blue eyes and lashes placed farther apart on the folded brim", "Wider placement"],
      eyeHatsTogether,
    ],
  },
  {
    id: "lavender-eye-hat",
    title: "Lavender eye hat",
    category: eyeHat,
    photos: [
      ["eye-hat-lavender.jpg", "Lavender crocheted hat with two eyes on the body and a folded brim", "Front"],
      eyeHatsTogether,
    ],
  },
  {
    id: "black-pink-eye-hat",
    title: "Black and pink eye hat",
    category: eyeHat,
    swipe: { layout: "side-by-side", views: [{ photo: 0 }, { photo: 1, rotation: 90 }] },
    photos: [
      ["eye-hat-black-pink-front.jpg", "Black crocheted hat with eyes and a pink stripe above the brim", "Front"],
      ["eye-hat-black-pink-back.jpg", "Reverse of the black crocheted hat, showing the pink edge without eyes", "Back"],
      eyeHatsTogether,
    ],
  },
  {
    id: "yellow-eye-hat",
    title: "Yellow eye hat",
    category: eyeHat,
    photos: [
      ["eye-hat-yellow.jpg", "Yellow crocheted hat with two eyes and a gray lower edge", "Front"],
      eyeHatsTogether,
    ],
  },
  {
    id: "green-white-eye-hat",
    title: "Green and white eye hat",
    category: eyeHat,
    photos: [
      ["eye-hat-green-white-front.jpg", "Green and white crocheted hat with two eyes and lashes", "Front"],
      eyeHatsTogether,
    ],
  },
  {
    id: "cream-tan-eye-hat",
    title: "Cream and tan eye hat",
    category: eyeHat,
    swipe: { views: [{ photo: 0, rotation: -90 }] },
    photos: [
      ["eye-hat-cream-tan-side.jpg", "Cream crocheted hat with a tan band seen from the side", "Side view"],
      eyeHatsTogether,
    ],
  },
  {
    id: "green-pompom-hat",
    title: "Green striped pompom hat",
    category: eyeHat,
    swipe: { views: [{ photo: 0, rotation: -90 }] },
    photos: [
      ["eye-hat-green-white-side.jpg", "Gray and green striped crocheted hat with a pompom, seen from the side", "Side view"],
      eyeHatsTogether,
    ],
  },
];
