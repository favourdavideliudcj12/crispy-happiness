const facts = [
  "Nairobi is the capital and largest city of Kenya.",
  "Mount Kenya is the second-highest mountain in Africa.",
  "Kenya's coastline meets the Indian Ocean.",
  "Kiswahili and English are Kenya's official languages."
];

const factButton = document.querySelector("#fact-button");
const factText = document.querySelector("#fact");
let factIndex = 0;

factButton.addEventListener("click", () => {
  factText.textContent = facts[factIndex];
  factIndex = (factIndex + 1) % facts.length;
});
