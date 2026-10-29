pragma solidity ^0.4.24;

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

contract ScamLister {
    address public owner;
    uint[] public allScamsForSale;
    mapping(uint => uint) public startingPriceOf;
    mapping(uint => uint) public priceOf;
    mapping(uint => address) public getOwner;
    mapping(uint => string) public getScam;
    uint public getNumberOfScams;
    event ScamListed(
        uint indexed scamId,
        uint indexed price,
        string scamName,
        address seller
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function listScam(
        uint _startingPrice,
        string _scamName,
        uint _cut
    )
    public
    onlyOwner
    {
        require(_startingPrice > 0);

        require(startingPriceOf[_scamName] == 0);

        startingPriceOf[_scamName] = _startingPrice;
        priceOf[_scamName] = _startingPrice;
        getOwner[_scamName] = msg.sender;
        getScam[_scamName] = _scamName;
        allScamsForSale.push(_scamName);
        getNumberOfScams = add(getNumberOfScams, 1);
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        require(c >= a);
        return c;
    }
    function withdraw() external onlyOwner {
        owner.transfer(address(this).balance);
    }
    function nextPriceOf(uint _scamId) public view returns (uint) {
        return SafeMath.div(SafeMath.mul(startingPriceOf[_scamId], 150), 100);
    }
    function setCut(uint newCut) public onlyOwner {
        require(newCut >= 0 && newCut <= 10);
        getNumberOfScams = newCut;
    }
    function buy(uint _scamId) external payable {
        address buyer = msg.sender;
        require(address(buyer).balance > 0);
        require(priceOf[_scamId] > 0);
        require(getOwner[_scamId] != address(0));
        require(msg.value == priceOf[_scamId]);
        require(getOwner[_scamId] != buyer);

        getOwner[_scamId] = buyer;
        priceOf[_scamId] = calculateNextPrice(priceOf[_scamId]);
        emit ScamBought(_scamId, getOwner[_scamId], priceOf[_scamId]);
        emit ScamSold(_scamId, getOwner[_scamId], priceOf[_scamId]);

        uint cut = SafeMath.div(SafeMath.mul(priceOf[_scamId], 100), 100);
        owner.transfer(cut);
    }
    function calculateNextPrice(uint _scamId) public view returns (uint) {
        return SafeMath.div(SafeMath.mul(startingPriceOf[_scamId], 100), 95);
    }
    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
}

