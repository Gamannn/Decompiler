pragma solidity ^0.4.18;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256) {
    if (a == 0) {
      return 0;
    }
    uint256 c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract ScamMarket {
    address public owner;
    uint[] private allScamsForSale_;
    mapping(uint => uint) public startingPriceOf;
    mapping(uint => uint) public priceOf;
    mapping(uint => address) public getOwner;
    mapping(uint => string) public getScam;
    uint cut = 10;
    event LogListed(
        uint indexed scamId,
        address indexed seller,
        uint price
    );
    event LogBought(
        uint indexed scamId,
        address indexed buyer,
        uint price
    );
    modifier onlyOwner {
      require(msg.sender == owner);
      _;
    }

    function listScam(uint scamId, string scamName, uint price) public onlyOwner {

        require(price > 0);

        require(startingPriceOf[scamId] == 0);

        require(getOwner[scamId] == 0x0);

        getOwner[scamId] = owner;
        startingPriceOf[scamId] = price;
        priceOf[scamId] = price;

        getScam[scamId] = scamName;

        allScamsForSale_.push(scamId);
    }
    function withdraw() public onlyOwner {
        owner.transfer(this.balance);
    }
    function nextPriceOf(uint scamId) public view returns (uint) {
        return calculateNextPrice(priceOf[scamId]);
    }
    function setCut(uint newCut) public onlyOwner {
        require(newCut >= 0 && newCut <= 10);
        cut = newCut;
    }
    function buy(uint scamId) external payable {
      address scamContract = getOwner[scamId];
      require(scamContract != address(0));
      require(priceOf[scamId] > 0);
      require(msg.value == priceOf[scamId]);
      require(getOwner[scamId] != msg.sender);

      address oldOwner = getOwner[scamId];

      getOwner[scamId] = msg.sender;
      priceOf[scamId] = nextPriceOf(scamId);

      LogBought(scamId, msg.sender, getScam[scamId]);
      LogBought(scamId, oldOwner, getScam[scamId]);

      uint fee = SafeMath.div(SafeMath.mul(priceOf[scamId],cut),100);
      uint amountToSend = priceOf[scamId]-fee;
      oldOwner.transfer(amountToSend);
    }
    function calculateNextPrice(uint scamId) view public returns (uint){
      return SafeMath.div(SafeMath.mul(priceOf[scamId],75),100);
    }
    function allScamsForSale() external view returns (uint[]) {
        return allScamsForSale();
    }
    function setOwner(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function getNumberOfScams() external view returns (uint) {
        return allScamsForSale_.length;
    }
}

