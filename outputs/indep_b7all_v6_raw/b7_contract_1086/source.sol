pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

library SafeERC20 {

    using AddressUtils for address;

    bytes4 constant private ERC20_INTERFACE_ID = 0x90f8db6f;

    function safeTransfer(IERC20 token, address to, uint256 value) internal {
        require(token.transfer(to, value));
    }

    function safeTransferFrom(
        IERC20 token,
        address from,
        address to,
        uint256 value
    )
        internal
    {
        require(token.transferFrom(from, to, value));
    }

    function safeApprove(IERC20 token, address spender, uint256 value) internal {
        require(token.approve(spender, value));
    }

    function safeIncreaseAllowance(IERC20 token, address spender, uint256 value) internal {
        uint256 newAllowance = token.allowance(address(this), spender).add(value);
        require(token.approve(spender, newAllowance));
    }

    function safeDecreaseAllowance(IERC20 token, address spender, uint256 value) internal {
        uint256 newAllowance = token.allowance(address(this), spender).sub(value);
        require(token.approve(spender, newAllowance));
    }

    function staticTokenBalanceOf(IERC20 token, address who) internal view returns (uint256) {
        return token.balanceOf(who);
    }

    function staticTokenAllowance(IERC20 token, address owner, address spender) internal view returns (uint256) {
        return token.allowance(owner, spender);
    }

    function setApprovalForAll(IERC721NonFungible token, address to, bool approved) internal {
        require(token.setApprovalForAll(to, approved));
    }

    function safeTransferFrom(IERC721NonFungible token, address from, address to, uint256 id) internal {
        require(token.ownerOf(id) == from);
        require(token.safeTransferFrom(from, to, id));
    }

    function safeBatchTransferFrom(IERC721NonFungible token, address from, address to, uint256[] ids) internal {
        require(token.supportsInterface(ERC721_ENUMERABLE_INTERFACE_ID));

        for (uint256 i = 0; i < ids.length; i++) {
            require(token.ownerOf(ids[i]) == from);
            require(token.safeTransferFrom(from, to, ids[i]));
        }
    }

    function safeTransferFromWithFallback(IERC721NonFungible token, address from, address to, uint256 id) internal {
        if (!token.supportsInterface(ERC721_TOKEN_RECEIVER_INTERFACE_ID)) {
            token.safeTransferFrom(from, to, id);
        } else {
            require(token.ownerOf(id) == from);
            require(token.safeTransferFrom(from, to, id, ""));
        }
    }

    function safeBatchTransferFromWithFallback(IERC721NonFungible token, address from, address to, uint256[] ids) internal {
        if (!token.supportsInterface(ERC721_TOKEN_RECEIVER_INTERFACE_ID)) {
            token.safeBatchTransferFrom(from, to, ids);
        } else {
            require(token.supportsInterface(ERC721_ENUMERABLE_INTERFACE_ID));
            for (uint256 i = 0; i < ids.length; i++) {
                require(token.ownerOf(ids[i]) == from);
                require(token.safeTransferFrom(from, to, ids[i], ""));
            }
        }
    }
}

interface IERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

library AddressUtils {

    function isContract(address addr) internal view returns (bool) {
        uint256 size;

        assembly { size := extcodesize(addr) }
        return size > 0;
    }
}

contract Axies {
    mapping(bytes4 => bool) public supportsInterface;
    address public whitelistSetterAddress;
    address public ceoAddress;
    address public cfoAddress;
    address public cooAddress;
    address public geneManager;
    address public spawningManager;
    address public marketplaceManager;
    address public retirementManager;
    mapping(address => bool) public whitelistedByeSayer;
    mapping(address => bool) public whitelistedGeneScientist;
    mapping(address => bool) public whitelistedMarketplace;
    mapping(address => bool) public whitelistedSpawner;
    address private _owner;
    bool private _paused;
    uint256 public totalSupply;
    mapping(uint256 => uint256) public tokenByIndex;
    mapping(uint256 => uint256[]) private _ownedTokens;
    mapping(uint256 => mapping(address => bool)) private _ownedTokensApprovals;
    mapping(uint256 => address) public getAxie;
    mapping(uint256 => uint256) public getAxieId;
    mapping(uint256 => address) public getAxieOwner;
    mapping(address => uint256) public balanceOf;
    mapping(uint256 => string) public tokenURI;
    string public constant name = "Axies";
    string public constant symbol = "AXY";
    string public tokenURIPrefix = "";
    string public tokenURISuffix = ".json";
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 indexed tokenId
    );
    event Approval(
        address indexed owner,
        address indexed approved,
        uint256 indexed tokenId
    );
    event ApprovalForAll(
        address indexed owner,
        address indexed operator,
        bool approved
    );
    event Pause();
    event Unpause();
    modifier onlyWhitelistedByeSayer() {
        require(whitelistedByeSayer[msg.sender]);
        _;
    }
    modifier onlyWhitelistedGeneScientist() {
        require(whitelistedGeneScientist[msg.sender]);
        _;
    }
    modifier onlyWhitelistedMarketplace() {
        require(whitelistedMarketplace[msg.sender]);
        _;
    }
    modifier onlyWhitelistedSpawner() {
        require(whitelistedSpawner[msg.sender]);
        _;
    }
    modifier onlyCeo() {
        require(msg.sender == ceoAddress);
        _;
    }
    modifier onlyCFO() {
        require(msg.sender == cfoAddress);
        _;
    }
    modifier onlyCOO() {
        require(msg.sender == cooAddress);
        _;
    }
    modifier onlyGeneManager() {
        require(msg.sender == geneManager);
        _;
    }
    modifier onlySpawningManager() {
        require(msg.sender == spawningManager);
        _;
    }
    modifier onlyMarketplaceManager() {
        require(msg.sender == marketplaceManager);
        _;
    }
    modifier onlyRetirementManager() {
        require(msg.sender == retirementManager);
        _;
    }
    modifier onlyWhitelistSetter() {
        require(msg.sender == whitelistSetterAddress);
        _;
    }
    modifier whenNotPaused() {
        require(!_paused);
        _;
    }
    modifier whenPaused() {
        require(_paused);
        _;
    }

    function getApproved(uint256 _tokenId) external view returns (address) {
        require(getAxie[_tokenId] != address(0));
        return getAxieOwner[_tokenId];
    }
    function approve(address to, uint256 tokenId) external {
        address owner = getAxie(tokenId);

        require(owner != address(0));
        require(_isApprovedOrOwner(msg.sender, tokenId));

        require(!_paused);

        address currentApproved = getAxie[tokenId];
        require(currentApproved != to);

        getAxie[tokenId] = to;

        emit Approval(owner, to, tokenId);
    }
    function _isApprovedOrOwner(address spender, uint256 tokenId) internal view returns (bool) {
        address owner = getAxie(tokenId);
        return (
            owner == spender ||
            getApproved(tokenId) == spender ||
            isApprovedForAll(owner, spender)
        );
    }
    function rebirthAxie(uint256 _axieId, uint256 _newAxieId) external onlyWhitelistedByeSayer {
        require(getAxie[_axieId] != address(0));
        require(ceoAddress != address(0));

        if (!ceoAddress.call.value(0)(abi.encodePacked("rebirth", _axieId, _newAxieId))) revert();

        tokenURI[_newAxieId] = tokenURI[_axieId];
        tokenURIIndex[_newAxieId] = tokenURIIndex[_axieId];

        emit Rebirth(_axieId, _newAxieId, now);
    }
    function setRetirementManager(address _retirementManager) external onlyCFO {
        retirementManager = _retirementManager;
    }
    function setGeneScientist(address _geneScientistAddress, bool _isWhitelisted) external onlyWhitelistSetter {
        require(whitelistedGeneScientist[_geneScientistAddress] != _isWhitelisted);
        whitelistedGeneScientist[_geneScientistAddress] = _isWhitelisted;
    }
    function transferFrom(
        address from,
        address to,
        uint256 tokenId
    )
    public payable {
        _transferFrom(from, to, tokenId);
    }
    function _transferFrom(
        address from,
        address to,
        uint256 tokenId
    )
    internal {
        require(getAxieOwner[tokenId] == from);
        require(to != address(0));

        clearApprovalAndTransfer(from, to, tokenId);
    }
    function clearApprovalAndTransfer(
        address from,
        address to,
        uint256 tokenId
    )
    private {

        removeTokenFromOwner(from, tokenId);

        addTokenToOwner(to, tokenId);

        emit Transfer(from, to, tokenId);
    }
    function removeTokenFromOwner(address from, uint256 tokenId) internal {
        require(getAxieOwner[tokenId] == from);

        uint256 tokenIndex = tokenIndexOf(from, tokenId);
        if (tokenIndex != uint256(tokenIndex)) {
            uint256 lastTokenIndex = balanceOf[from].sub(1);
            uint256 lastToken = tokenOfOwnerByIndex(from, lastTokenIndex);

            tokenByIndex[tokenIndex] = lastToken;
            _ownedTokens[from][tokenIndex] = lastToken;
            _ownedTokens[from][lastTokenIndex] = tokenId;
        }

        delete _ownedTokens[from][balanceOf[from]];
        delete tokenByIndex[tokenIndex];
        getAxie[tokenId] = address(0);
        getAxieOwner[tokenId] = address(0);
        balanceOf[from] -= 1;
    }
    function addTokenToOwner(address to, uint256 tokenId) internal {
        uint256 length = balanceOf[to];
        tokenByIndex[length] = tokenId;
        _ownedTokens[to].push(tokenId);
        getAxie[tokenId] = to;
        getAxieOwner[tokenId] = to;
        balanceOf[to] += 1;
    }
    function tokenIndexOf(address owner, uint256 tokenId) internal view returns (uint256) {
        for (uint256 i = 0; i < _ownedTokens[owner].length; i++) {
            if (_ownedTokens[owner][i] == tokenId) {
                return i;
            }
        }
        assert(false);
    }
    function setCEO(address _newCEO) external onlyWhitelistSetter {
        require(_newCEO != address(0));
        ceoAddress = _newCEO;
    }
    function setCOO(address _newCOOAddress) external onlyWhitelistSetter {
        cooAddress = _newCOOAddress;
    }
    function tokenOfOwnerByIndex(
        address owner,
        uint256 index
    )
        external
        view
        returns (uint256)
    {
        require(owner != address(0));
        require(index < balanceOf[owner]);

        return _ownedTokens[owner][index];
    }
    function setMarketplaceManager(address _marketplaceManager) external onlyCeo {
        marketplaceManager = _marketplaceManager;
    }
    function unpause() external onlyCeo whenPaused {
        _paused = false;
    }
    function safeTransferFrom(
        address from,
        address to,
        uint256 tokenId
    )
        external
    {
        safeTransferFrom(from, to, tokenId, "");
    }
    function setCFO(address _newCFO) external onlyCeo {
        cfoAddress = _newCFO;
    }
    function setWhitelistSetter(address _newWhitelistSetterAddress) external onlyWhitelistSetter {
        whitelistSetterAddress = _newWhitelistSetterAddress;
    }
    function paused() public view returns(bool) {
        return _paused;
    }
    function spawnAxie(uint256 axieId, address newOwner) external onlyWhitelistedSpawner returns (uint256) {
        return _spawnAxie(axieId, newOwner);
    }
    function _spawnAxie(uint256 axieId, address newOwner) internal returns (uint256) {
        require(newOwner != address(0));
        uint256 newItemId = _mint(newOwner, axieId);
        return newItemId;
    }
    function _mint(address to, uint256 tokenId) internal returns (uint256) {
        super._mint(to, tokenId);
        return tokenId;
    }
    function withdrawBalance() external onlyCFO {
        address myAddress = this;
        uint256 etherBalance = myAddress.balance;
        cfoAddress.transfer(etherBalance);
    }
    function ownerOf(uint256 _tokenId) external view returns (address owner) {
        owner = getAxieOwner[_tokenId];
        require(owner != address(0));
    }
    function setMarketplace(address _marketplaceAddress, bool _isWhitelisted) external onlyWhitelistSetter {
        require(whitelistedMarketplace[_marketplaceAddress] != _isWhitelisted);
        whitelistedMarketplace[_marketplaceAddress] = _isWhitelisted;
    }
    function setByeSayer(address _newByeSayer, bool _isWhitelisted) public onlyWhitelistSetter {
        require(whitelistedByeSayer[_newByeSayer] != _isWhitelisted);
        whitelistedByeSayer[_newByeSayer] = _isWhitelisted;
    }
    function pause() external onlyCeoOrCFOOrCOO whenNotPaused {
        _paused = true;
    }
    function whenNotPaused() view internal returns (bool) {
        return !_paused;
    }
    function setSpawningManager(address _newSpawningManager) external onlyCeo {
        spawningManager = _newSpawningManager;
    }
    function setGeneManager(address _geneManager) external onlyCeo {
        geneManager = _geneManager;
    }
    function setSpawner(address _spawnerAddress, bool _isWhitelisted) external onlyCeo {
        require(whitelistedSpawner[_spawnerAddress] != _isWhitelisted);
        whitelistedSpawner[_spawnerAddress] = _isWhitelisted;
    }
    function setApprovalForAll(address to, bool approved) public whenNotPaused {
        require(to != msg.sender);
        _ownedTokensApprovals[msg.sender][to] = approved;
        emit ApprovalForAll(msg.sender, to, approved);
    }
    function _burn(address _from, uint256 _tokenId) internal {
        super._burn(_from, _tokenId);

        delete getAxie[_tokenId];

        uint256 tokenIndex = tokenByIndex[_tokenId];
        uint256 lastTokenIndex = totalSupply.sub(1);
        uint256 lastToken = tokenByIndex[lastTokenIndex];

        tokenByIndex[tokenIndex] = lastToken;
        _ownedTokens[_from].value[tokenIndex] = _ownedTokens[_from].value[lastTokenIndex];

        delete tokenByIndex[lastTokenIndex];

        delete _ownedTokens[_from].value[lastTokenIndex];
        delete _ownedTokens[_from].length;

        balanceOf[_from] = 0;
    }
    function deleteMappingValue(mapping(uint256 => T) storage m, uint256 key) private {
        delete m[key];
    }
    function deleteMappingValues(mapping(uint256 => T) storage m, uint256[] keys) private {
        for (uint i = 0; i < keys.length; i++) {
            delete m[keys[i]];
        }
    }
    function isApprovedForAll(
        address owner,
        address operator
    )
    public view returns (bool) {
        return _ownedTokensApprovals[owner][operator];
    }
    function setTokenURIAffixes(string _tokenURIPrefix, string _tokenURISuffix) external onlyWhitelistSetter {
        tokenURIPrefix = _tokenURIPrefix;
        tokenURISuffix = _tokenURISuffix;
    }
}


// dropped 4 malformed fragment(s) from the model output
