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
    string public constant NAME = "cryptoyo";
    string public constant SYMBOL = "CYC";
    uint256 public totalSupply;
    uint256 private startingPrice = 0.001 ether;
    uint256 private constant PROMO_CREATION_LIMIT = 5000;
    uint256 private firstStepLimit = 3 * 10**15;
    uint256 private secondStepLimit = 5 * 10**15;
    mapping (uint256 => address) public collectibleIndexToOwner;
    mapping (address => uint256) ownershipTokenCount;
    mapping (uint256 => address) public collectibleIndexToApproved;
    mapping (uint256 => uint256) collectibles;
    address public ceoAddress;
    address public cooAddress;
    uint256 public promoCreatedCount;
    bool public implementsERC721 = true;
    event Transfer(address indexed from, address indexed to, uint256 collectibleId);
    event Approval(address indexed owner, address indexed approved, uint256 collectibleId);
    event CollectibleCreated(uint256 indexed collectibleId, address indexed owner, uint256 priceInWei);
    modifier onlyCEO() {
        require(msg.sender == ceoAddress);
        _;
    }
    modifier onlyCOO() {
        require(msg.sender == cooAddress);
        _;
    }
    modifier canTransfer(uint256 _collectibleId) {
        require(_isApprovedOrOwner(msg.sender, _collectibleId));
        _;
    }

    function _isApprovedOrOwner(address _claimant, uint256 _collectibleId) internal view returns (bool) {
        return collectibleIndexToApproved[_collectibleId] == _claimant || collectibleIndexToOwner[_collectibleId] == _claimant;
    }
    function name() external pure returns (string) {
        return NAME;
    }
    function approve(address _to, uint256 _collectibleId) public canTransfer(_collectibleId) {
        collectibleIndexToApproved[_collectibleId] = _to;
        Approval(collectibleIndexToOwner[_collectibleId], _to, _collectibleId);
    }
    function payout(address _payoutAddress) external {
        require((msg.sender == ceoAddress) || (msg.sender == cooAddress));

        _payout(_payoutAddress);
    }
    function _payout(address _payoutAddress) private {
        if (_payoutAddress == address(0)) {

            ceoAddress.transfer(this.balance);
        } else {

            _payoutAddress.transfer(this.balance);
        }
    }
    function transferFrom(address _from, address _to, uint256 _collectibleId) public canTransfer(_collectibleId) {
        require(_to != address(0));

        _transfer(_from, _to, _collectibleId);
    }
    function _transfer(address _from, address _to, uint256 _collectibleId) internal {

        ownershipTokenCount[_to]++;
        collectibleIndexToOwner[_collectibleId] = _to;

        if (_from != address(0)) {
            ownershipTokenCount[_from]--;
            delete collectibleIndexToApproved[_collectibleId];
        }

        Transfer(_from, _to, _collectibleId);
    }
    function setCEO(address _newCEO) external onlyCEO {
        require(_newCEO != address(0));

        ceoAddress = _newCEO;
    }
    function setCOO(address _newCOO) external onlyCEO {
        require(_newCOO != address(0));

        cooAddress = _newCOO;
    }
    function ownerOf(uint256 _collectibleId) public view returns (address owner) {
        owner = collectibleIndexToOwner[_collectibleId];
        require(owner != address(0));
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return ownershipTokenCount[_owner];
    }
    function getCollectible(uint256 _collectibleId) public view returns (
        uint256 price,
        uint256 birthday,
        address owner,
        uint256 collectibleId
    ) {
        uint256 collectibleIdCopy = collectibles[_collectibleId];
        address ownerCopy = collectibleIndexToOwner[_collectibleId];

        if (collectibleIdCopy == 0) {
            collectibleIdCopy = startingPrice;
        }

        price = collectibleIdCopy;
        birthday = collectibleId;
        owner = ownerCopy;
        collectibleId = _collectibleId;
    }
    function symbol() public pure returns (string result) {
        return SYMBOL;
    }
    function transfer(address _to, uint256 _collectibleId) public canTransfer(_collectibleId) {
        require(_addressNotNull(_to));
        _transfer(collectibleIndexToOwner[_collectibleId], _to, _collectibleId);
    }
    function _addressNotNull(address _to) internal pure returns (bool) {
        return _to != address(0);
    }
    function createPromoCollectible(uint256 _collectibleId, address _owner, uint256 _priceInWei) public onlyCOO {
        require(collectibleIndexToOwner[_collectibleId] == address(0));

        require(promoCreatedCount < PROMO_CREATION_LIMIT);

        address defaultOwner = _owner;
        if (_owner == address(0)) {
            defaultOwner = cooAddress;
        }

        uint256 priceInWei = _priceInWei > 0 ? _priceInWei : startingPrice;

        promoCreatedCount++;
        _createCollectible(_collectibleId, priceInWei);
        _transfer(address(0), defaultOwner, _collectibleId);
    }
    function _createCollectible(uint256 _collectibleId, uint256 _priceInWei) internal {
        collectibles[_collectibleId] = _priceInWei;
        totalSupply++;
        CollectibleCreated(_collectibleId, collectibleIndexToOwner[_collectibleId], totalSupply);
    }
    function takeOwnership(uint256 _collectibleId) public canTransfer(_collectibleId) {
        address newOwner = msg.sender;
        address oldOwner = collectibleIndexToOwner[_collectibleId];
        _transfer(oldOwner, newOwner, _collectibleId);
    }
    function priceOf(uint256 _collectibleId) public view returns (uint256 price) {
        if(collectibles[_collectibleId] != 0) {
            return collectibles[_collectibleId];
        } else {
            return startingPrice;
        }
    }
    function purchase(uint256 _collectibleId) public payable {
        address oldOwner = collectibleIndexToOwner[_collectibleId];
        uint256 sellingPrice = collectibles[_collectibleId];

        if (sellingPrice == 0) {
            sellingPrice = startingPrice;
        }

        address seller = collectibleIndexToOwner[_collectibleId];
        require(_addressNotNull(seller));

        require(_addressNotNull(oldOwner));
        require(msg.value >= sellingPrice);

        uint256 payment = SafeMath.div(SafeMath.mul(sellingPrice, 94), 100);
        uint256 fee = SafeMath.sub(sellingPrice, payment);

        if (promoCreatedCount < PROMO_CREATION_LIMIT) {
            if (totalSupply < firstStepLimit) {
                payment = SafeMath.div(SafeMath.mul(payment, 200), 100);
            } else if (totalSupply < secondStepLimit) {
                payment = SafeMath.div(SafeMath.mul(payment, 120), 100);
            } else {
                payment = SafeMath.div(SafeMath.mul(payment, 115), 100);
            }
            collectibles[_collectibleId] = SafeMath.div(SafeMath.mul(sellingPrice, 145), 100);
        }

        _transfer(oldOwner, msg.sender, _collectibleId);
        CollectibleCreated(_collectibleId, collectibleIndexToOwner[_collectibleId], collectibles[_collectibleId]);

        if (oldOwner != address(this) && oldOwner != address(0)) {
            oldOwner.transfer(payment);
        }

        msg.sender.transfer(fee);
    }
}
