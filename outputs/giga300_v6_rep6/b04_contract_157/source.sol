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

contract CryptoYocto {
    string public constant NAME = "cryptoyoUcollect";
    string public constant SYMBOL = "CYC";
    bool public implementsERC721 = true;
    uint256 public totalSupply = 0;
    uint256 private startingPrice = 0.001 ether;
    uint256 private constant PROMO_CREATION_LIMIT = 5000;
    uint256 private firstStepLimit = 0.05 ether;
    uint256 private secondStepLimit = 0.1 ether;
    mapping (uint256 => address) public collectibleIndexToOwner;
    mapping (address => uint256) ownershipTokenCount;
    mapping (uint256 => address) public collectibleIndexToApproved;
    mapping (uint256 => uint256) collectibleIndexToPrice;
    address public ceoAddress;
    address public cooAddress;
    uint256 public promoCreatedCount;
    event Transfer(address from, address to, uint256 tokenId);
    event Approval(address owner, address approved, uint256 tokenId);
    modifier onlyCEO() {
        require(msg.sender == ceoAddress);
        _;
    }
    modifier onlyCOO() {
        require(msg.sender == cooAddress);
        _;
    }
    modifier onlyCLevel() {
        require(
            msg.sender == ceoAddress ||
            msg.sender == cooAddress
        );
        _;
    }

    function name() external view returns (string) {
        return NAME;
    }
    function approve(address _to, uint256 _tokenId) public {
        require(_owns(msg.sender, _tokenId));
        collectibleIndexToApproved[_tokenId] = _to;
        Approval(msg.sender, _to, _tokenId);
    }
    function _owns(address claimant, uint256 _tokenId) private view returns (bool) {
        return claimant == collectibleIndexToOwner[_tokenId];
    }
    function payout(address _to) public {
        require(msg.sender == ceoAddress || msg.sender == cooAddress);

        _payout(_to);
    }
    function _payout(address _to) internal {
        if (_to == address(0)) {

            ceoAddress.transfer(this.balance);
        } else {
            _to.transfer(this.balance);
        }
    }
    function transferFrom(address _from, address _to, uint256 _tokenId) public {

        require(_owns(_from, _tokenId));
        require(_approved(_to, _tokenId));

        _transfer(_from, _to, _tokenId);
    }
    function _approved(address _to, uint256 _tokenId) private view returns (bool) {
        return collectibleIndexToApproved[_tokenId] == _to;
    }
    function _transfer(address _from, address _to, uint256 _tokenId) private {

        ownershipTokenCount[_to]++;
        collectibleIndexToOwner[_tokenId] = _to;

        if (_from != address(0)) {
            ownershipTokenCount[_from]--;
            delete collectibleIndexToApproved[_tokenId];
        }

        Transfer(_from, _to, _tokenId);
    }
    function setCEO(address _newCEO) external onlyCEO {
        require(_newCEO != address(0));

        ceoAddress = _newCEO;
    }
    function setCOO(address _newCOO) public onlyCEO {
        require(_newCOO != address(0));

        cooAddress = _newCOO;
    }
    function ownerOf(uint256 _tokenId) public view returns (address owner) {
        owner = collectibleIndexToOwner[_tokenId];
        require(owner != address(0));
    }
    function balanceOf(address _owner) public view returns (uint256 count) {
        return ownershipTokenCount[_owner];
    }
    function getCollectible(uint256 _tokenId)
        public
        view
        returns (
            string memory,
            uint256,
            address
        )
    {
        uint256 blockNumber = collectibleIndexToPrice[_tokenId];
        uint256 price = _priceInWei(blockNumber);

        return [
            collectibleIndexToOwner[_tokenId],
            price,
            collectibleIndexToApproved[_tokenId]
        ];
    }
    function _priceInWei(uint256 _blockNumber)
        internal
        view
        returns (uint256)
    {

        if (_blockNumber < startingPrice) {
            return SafeMath.mul(_blockNumber, 200);
        } else if (_blockNumber < firstStepLimit) {
            return SafeMath.mul(_blockNumber, 94);
        } else {
            return SafeMath.mul(_blockNumber, 91);
        }
    }
    function symbol() public pure returns (string) {
        return SYMBOL;
    }
    function transfer(address _to, uint256 _tokenId) public {
        require(_owns(msg.sender, _tokenId));
        require(_addressNotNull(_to));

        _transfer(msg.sender, _to, _tokenId);
    }
    function _addressNotNull(address _to) private pure returns (bool) {
        return _to != address(0);
    }
    function createPromoCollectible(uint256 _tokenId, address _owner, uint256 _price) public onlyCOO {
        require(collectibleIndexToOwner[_tokenId] == address(0));
        if (promoCreatedCount < PROMO_CREATION_LIMIT) {
            require(_owner != address(0));
            if (_price <= 0) {
                _price = startingPrice;
            }

            promoCreatedCount++;
            _createCollectible(_tokenId, _price);
            _transfer(address(0), _owner, _tokenId);
        }
    }
    function _createCollectible(uint256 _tokenId, uint256 _price) internal {
        collectibleIndexToPrice[_tokenId] = _price;
        totalSupply++;
        Transfer(address(0), collectibleIndexToOwner[_tokenId], _tokenId);
    }
    function takeOwnership(uint256 _tokenId) public {
        address newOwner = msg.sender;
        address oldOwner = collectibleIndexToOwner[_tokenId];
        require(_addressNotNull(newOwner));
        require(_approved(newOwner, _tokenId));
        _transfer(oldOwner, newOwner, _tokenId);
    }
    function priceOf(uint256 _tokenId) public view returns (uint256) {
        if (collectibleIndexToPrice[_tokenId] == 0) {
            return startingPrice;
        } else {
            return collectibleIndexToPrice[_tokenId];
        }
    }
    function purchase(uint256 _tokenId) public payable {
        address oldOwner = collectibleIndexToOwner[_tokenId];
        address newOwner = msg.sender;
        uint256 price = collectibleIndexToPrice[_tokenId];

        if(price == 0){
            price = startingPrice;
        }

        require(_addressNotNull(newOwner));
        require(msg.value >= price);

        uint256 payment = uint256(SafeMath.div(SafeMath.mul(price, 94), 100));

        uint256 fee = uint256(SafeMath.sub(price, payment));

        if (price < firstStepLimit) {
            collectibleIndexToPrice[_tokenId] = uint256(SafeMath.div(SafeMath.mul(price, 94), 100));
        } else if (price < secondStepLimit) {
            collectibleIndexToPrice[_tokenId] = uint256(SafeMath.div(SafeMath.mul(price, 94), 100));
        } else {
            collectibleIndexToPrice[_tokenId] = uint256(SafeMath.div(SafeMath.mul(price, 94), 100));
        }

        _transfer(oldOwner, newOwner, _tokenId);

        Transfer(_tokenId, oldOwner, newOwner);

        if (oldOwner != address(this) && oldOwner != address(0)) {
            oldOwner.transfer(payment);
        }

        msg.sender.transfer(fee);
    }
}

