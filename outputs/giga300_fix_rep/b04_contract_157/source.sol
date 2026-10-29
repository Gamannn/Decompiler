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

contract CryptoYouCollectible {
    string public constant NAME = "cryptop-to-youCollected";
    string public constant SYMBOL = "CYC";
    uint256 public constant PROMO_CREATION_LIMIT = 5000;
    bool public implementsERC721 = true;
    uint256 private startingIndex;
    uint256 public totalSupply;
    uint256 public promoCreatedCount;
    mapping (uint256 => address) public collectibleIndexToOwner;
    mapping (uint256 => address) public collectibleIndexToApproved;
    mapping (address => uint256) ownershipTokenCount;
    mapping (address => mapping (uint256 => uint256)) ownedTokens;
    address public ceoAddress;
    address public cooAddress;
    event CollectibleCreated(uint256 indexed collectibleId, address indexed owner);
    event Transfer(address from, address to, uint256 collectibleId);
    event Approval(address owner, address approved, uint256 collectibleId);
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

    function name() public pure returns (string _name) { _name; }
    function approve(address _to, uint256 _collectibleId) public {
        require(_to != address(0));
        require(_owns(msg.sender, _collectibleId));

        collectibleIndexToApproved[_collectibleId] = _to;
        Approval(msg.sender, _to, _collectibleId);
    }
    function _owns(address _claimant, uint256 _collectibleId) internal view returns (bool) {
        return collectibleIndexToOwner[_collectibleId] == _claimant;
    }
    function payout(address _to) public onlyCLevel {
        _transfer(_to, this.balance);
    }
    function _transfer(address _to, uint256 _amount) internal {
        if (_to == address(0)) {

            ceoAddress.transfer(this.balance);
        } else {

            _to.transfer(_amount);
        }
    }
    function transferFrom(address from, address to, uint256 collectibleId) public {

        require(_isApprovedOrOwner(msg.sender, collectibleId));
        require(from != to);

        clearApprovalAndTransfer(from, to, collectibleId);
    }
    function _isApprovedOrOwner(address _claimant, uint256 _collectibleId) internal view returns (bool) {
        return (_claimant == collectibleIndexToOwner[_collectibleId]) || (_claimant == collectibleIndexToApproved[_collectibleId]);
    }
    function clearApprovalAndTransfer(address from, address to, uint256 collectibleId) private {
        collectibleIndexToOwner[collectibleId] = to;
        ownedTokens[from][collectibleId]++;
        ownedTokens[to][collectibleId]--;
        if (collectibleIndexToApproved[collectibleId] != address(0)) {
            delete collectibleIndexToApproved[collectibleId];
        }

        Transfer(from, to, collectibleId);
    }
    function setCEO(address _newCEO) public onlyCEO {
        require(_newCEO != address(0));

        ceoAddress = _newCEO;
    }
    function setCOO(address _newCOO) public onlyCEO {
        require(_newCOO != address(0));

        cooAddress = _newCOO;
    }
    function ownerOf(uint256 collectibleId)
        public
        view
        returns (address owner)
    {
        owner = collectibleIndexToOwner[collectibleId];
        require(owner != address(0));
    }
    function balanceOf(address _owner) public view returns (uint256 count) {
        return ownershipTokenCount[_owner];
    }
    function getCollectible(uint256 _collectibleId)
        view
        public
        returns (
            address owner,
            uint256 price,
            uint256 level
        )
    {
        Collectible storage collectible = collectibles[_collectibleId];
        owner = collectible.owner;
        price = collectible.price;
        level = collectible.level;
    }
    function symbol() public pure returns (string _symbol) {
        return SYMBOL;
    }
    function transfer(address _to, uint256 _collectibleId) public {

        transferFrom(msg.sender, _to, _collectibleId);
    }
    function createPromoCollectible(uint256 _collectibleId, address _owner, uint256 _price) public onlyCOO {
        require(collectibleIndexToOwner[_collectibleId] == address(0));

        require(promoCreatedCount < PROMO_CREATION_LIMIT);

        if (_owner != address(0)) {
            _transfer(address(0), _owner);
        } else {
            _owner = cooAddress;
        }

        createCollectible(_collectibleId, _owner, _price);
    }
    function createCollectible(uint256 _collectibleId, address _owner, uint256 _price) private {
        collectibleIndexToOwner[_collectibleId] = _owner;
        totalSupply += 1;
        CollectibleCreated(_collectibleId, _owner);
    }
    function takeOwnership(uint256 _collectibleId) public {
        address newOwner = msg.sender;
        address currentOwner = collectibleIndexToOwner[_collectibleId];
        require(_isApprovedOrOwner(msg.sender, _collectibleId));
        require(currentOwner != newOwner);

        clearApprovalAndTransfer(currentOwner, newOwner, _collectibleId);
    }
    function priceOf(uint256 _collectibleId) public view returns (uint256) {
        if(collectibleIndexToOwner[_collectibleId] == address(0)) {
            return startingIndexPrice;
        }

        return collectibleIndexToOwner[_collectibleId];
    }
    function purchase(uint256 _collectibleId) public payable{
        address _buyer = msg.sender;
        address currentOwner = collectibleIndexToOwner[_collectibleId];
        if(currentOwner==0){
            createPromoCollectible(_collectibleId,_buyer,totalSupply);
        }else{
            require(!isApprovedForAll(currentOwner, _buyer));
        }
        require(msg.value>=priceOf(_collectibleId));
        uint256 fee=SafeMath.div(SafeMath.mul(priceOf(_collectibleId),5),100);
        uint256 remainder=priceOf(_collectibleId)-fee;
        if(remainder<startingIndex){
            remainder=SafeMath.div(SafeMath.mul(priceOf(_collectibleId),98),100);
            fee=priceOf(_collectibleId)-remainder;
        }
        if(fee>0){
            collectibleIndexToOwner[_collectibleId]=msg.sender;
            transferInternal(_collectibleId,currentOwner,msg.sender);
            CollectibleCreated(_collectibleId, msg.sender);
            if(collectibleIndexToOwner[_collectibleId]!=address(this)&&collectibleIndexToOwner[_collectibleId]!=address(0)){
                ceoAddress.transfer(fee);
            }
        }
        _buyer.transfer(remainder);
    }
    function transferInternal(uint256 _collectibleId, address _from, address _to) internal {
        collectibleIndexToOwner[_collectibleId] = _to;

        ownershipTokenCount[_to]++;

        ownedTokens[_from][ownershipTokenCount[_from]] = _collectibleId;
        ownedTokens[_to][ownedTokens[_to].length - 1] = _collectibleId;

        Transfer(_from, _to, _collectibleId);
    }
}

