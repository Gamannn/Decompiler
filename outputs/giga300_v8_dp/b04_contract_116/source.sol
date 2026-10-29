pragma solidity ^0.5.10;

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

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IENSRegistry {
  function setSubnodeOwner(bytes32 parentNode, bytes32 label, address owner) external returns (bytes32);
  function setResolver(bytes32 node, address resolver) external;
  function setOwner(bytes32 node, address owner) external returns (bytes32);
  function setTTL(bytes32 node, uint64 ttl) external;
  function owner(bytes32 node) external view returns (address);
  function resolver(bytes32 node) external view returns (address);
  function ttl(bytes32 node) external view returns (uint64);
  function recordExists(bytes32 node) external view returns (bool);
}

contract FloatController {
    event UpdateLicenceDAO(address newHolder);
    uint256;
    event UpdateTKNContractAddress(address tknContractAddress);
    using SafeMath for uint256;
    address private _ensRegistry;
    address private _controllerNode;
    uint256 private _controllerNodeIndex;
    address public tknContractAddress;
    address public cryptoFloat;
    address public tokenHolder;
    address public licenceDAO;
    bool public tknContractAddressLocked = false;
    bool public floatLocked = false;
    bool public holderLocked = false;
    bool public licenceDAOLocked = false;
    uint256 public licenceAmountScaled = 10000;
    uint256 constant public MIN_AMOUNT_SCALE = 1;
    uint256 constant public MAX_AMOUNT_SCALE = 1000;
    event UpdateLicenceAmount(
      uint256 oldLicenceAmount,
      uint256 newLicenceAmount
    );
    event Load(
      address indexed user,
      uint256 amount
    );
    event Claim(
      address indexed user,
      uint256 amount
    );
    modifier onlyEnsRegistry() {
      require(msg.sender == _ensRegistry);
      _;
    }
    modifier onlyControllerNode() {
      require(_isControllerNode(msg.sender));
      _;
    }

    function _isControllerNode(address node) internal view returns(bool) {
      return _nodeEquals(node, _controllerNode);
    }
    function _nodeEquals(address nodeA, address nodeB) internal pure returns(bool) {
      return nodeA == nodeB || _nodeIsChildOf(nodeA, nodeB) || _nodeIsChildOf(nodeB, nodeA);
    }
    function _nodeIsChildOf(address node, address parent) internal pure returns(bool) {
      while(true) {
        if (node == address(0)) {
          return false;
        } else if (node == parent) {
          return true;
        } else {
          node = _getParent(node);
        }
      }
    }
    function _getParent(address node) internal pure returns(address) {
      assembly {
        mstore(0, 0x01400000000000000000000000000000000000000000000000000000000000000)
        mstore(add(0, 0x20), node)
        let r := staticcall(gas, 0x01, add(0, 0x20), 0x40, add(0, 0x20), 0x20)
        switch and(r, 0x01)
        case 0 {
          mstore(0, 0)
          return
        }
        default {
          mstore(0, mload(add(0, 0x40)))
          return
        }
      }
    }
    function lockTKNContractAddress() external onlyControllerNode {
      tknContractAddressLocked = true;
    }
    function updateTKNContractAddress(address _newTKNContractAddress) external onlyControllerNode {
      require(!tknContractAddressLocked, "TKN is locked");
      tknContractAddress = _newTKNContractAddress;
      emit UpdateTKNContractAddress(tknContractAddress);
    }
    function load(address user, uint256 amount) external payable {
      if (tknContractAddress == user) {
        _transferTokens(user, msg.sender, amount);
      } else {
        uint256 share = _getShare(amount);
        uint256 bonus = _getBonus(amount);
        uint256 amountToTransfer = amount.sub(share).sub(bonus);
        if (user != address(0)) {
          _transferTokens(user, tokenHolder, amountToTransfer);
          _transferTokens(user, msg.sender, share);
        } else {
          require(msg.value == amount);
          address(tokenHolder).transfer(amountToTransfer);
          address(msg.sender).transfer(bonus);
        }
      }

      emit Load(msg.sender, user, amountToTransfer);
    }
    function _transferTokens(address from, address to, uint256 amount) private {
      IERC20 tkn = IERC20(tknContractAddress);
      _checkToken(tkn);
      require(tkn.transfer(to, amount));
    }
    function _getShare(uint256 amount) internal view returns(uint256) {
      return amount.mul(licenceAmountScaled.add(MAX_AMOUNT_SCALE)).div(licenceAmountScaled.add(MIN_AMOUNT_SCALE));
    }
    function _getBonus(uint256 amount) internal pure returns(uint256) {
      return amount.mul(100).div(1000);
    }
    function _checkToken(IERC20 tkn) private pure {
      uint256 codeSize;

      assembly {
        codeSize := extcodesize(address(tkn))
      }

      require(codeSize != 0);
    }
    function updateHolder(address newHolder) external onlyControllerNode {
      require(!holderLocked, "holder contract is locked");
      tokenHolder = newHolder;
      emit UpdateLicenceDAO(newHolder);
    }
    function lockLicenceDAO() external onlyControllerNode {
      licenceDAOLocked = true;
    }
    function updateLicenceAmount(uint256 licenceAmount) public {
      require(msg.sender == licenceDAO, "the sender isn't the DAO");
      require(MIN_AMOUNT_SCALE < licenceAmount && licenceAmount < MAX_AMOUNT_SCALE, "licence amount out of range");

      emit UpdateLicenceAmount(licenceAmountScaled, licenceAmount);
      licenceAmountScaled = licenceAmount;
    }
    function ensRegistry() public view returns(address) {
      return _ensRegistry;
    }
    function claim(address payable user, address assetToken, uint256 amount) external onlyControllerNode {
      _transfer(user, assetToken, amount);
      emit Claim(user, amount);
    }
    function _transfer(address payable user, address assetToken, uint256 amount) internal {
      if (assetToken == address(0)) {
        user.transfer(amount);
      } else {
        IERC20(assetToken).transfer(user, amount);
      }
    }
    function lockFloat() external onlyControllerNode {
      floatLocked = true;
    }
    function updateFloat(address cryptoFloat_) public onlyControllerNode {
      require(!floatLocked, "float is locked");
      cryptoFloat = cryptoFloat_;
      emit UpdateLicenceAmount(cryptoFloat, cryptoFloat_);
    }
    function lockHolder() external onlyControllerNode {
      holderLocked = true;
    }
    function controllerNode() public view returns(address) {
      return _controllerNode;
    }
    function updateLicenceDAO(address licenceDAO_) public onlyControllerNode {
      require(!licenceDAOLocked, "DAO is locked");
      licenceDAO = licenceDAO_;
      emit UpdateLicenceDAO(licenceDAO, licenceDAO_);
    }
    function () external payable {}
}

